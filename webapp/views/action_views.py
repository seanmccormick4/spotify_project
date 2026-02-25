"""
Action views for user interactions (upload, process, etc.).
"""

from flask_appbuilder import BaseView, expose, has_access
from flask import request, flash, redirect, url_for
from werkzeug.utils import secure_filename
from webapp.transform import SpotifyDataTransformer
import os


class UploadView(BaseView):
    """View for uploading Spotify data."""
    
    route_base = "/upload"
    default_view = "upload"
    
    @expose("/")
    @has_access
    def upload(self):
        """Display the upload form."""
        return self.render_template("upload.jinja")
    
    @expose("/process", methods=["POST"])
    @has_access
    def process_upload(self):
        """Process uploaded Spotify JSON files."""
        
        # Check if files were uploaded
        if 'spotify_files' not in request.files:
            flash('No files uploaded', 'error')
            return redirect(url_for('UploadView.upload'))
        
        files = request.files.getlist('spotify_files')
        
        if not files or files[0].filename == '':
            flash('No files selected', 'error')
            return redirect(url_for('UploadView.upload'))
        
        # Create upload directory if it doesn't exist
        upload_dir = os.path.join(os.getcwd(), 'uploads')
        os.makedirs(upload_dir, exist_ok=True)
        
        # Save files temporarily
        temp_paths = []
        for file in files:
            if file and file.filename.endswith('.json'):
                filename = secure_filename(file.filename)
                filepath = os.path.join(upload_dir, filename)
                file.save(filepath)
                temp_paths.append(filepath)
        
        if not temp_paths:
            flash('No valid JSON files uploaded', 'error')
            return redirect(url_for('UploadView.upload'))
        
        # Validate files
        valid_files = []
        for path in temp_paths:
            if SpotifyDataTransformer.validate_spotify_file(path):
                valid_files.append(path)
            else:
                os.remove(path)
        
        if not valid_files:
            flash('No valid Spotify export files found. Please make sure you uploaded StreamingHistory JSON files.', 'error')
            return redirect(url_for('UploadView.upload'))
        
        # Process the data
        try:
            from webapp.app import db
            transformer = SpotifyDataTransformer(db.session)
            stats = transformer.process_upload(valid_files)
            
            # Clean up temp files
            for path in valid_files:
                os.remove(path)
            
            flash(f"Success! Cleared {stats['plays_deleted']} old play logs and imported fresh data. "
                  f"Processed {stats['total_plays']} plays from your Spotify history. "
                  f"Artists: {stats['unique_artists']}, Songs: {stats['unique_songs']}. "
                  f"Inserted {stats['plays_inserted']} new play records.", 
                  'success')
            
            return redirect(url_for('PlaylogModelView.list'))
            
        except Exception as e:
            # Clean up on error
            for path in valid_files:
                if os.path.exists(path):
                    os.remove(path)
            
            flash(f'Error processing files: {str(e)}', 'danger')
            import traceback
            print(traceback.format_exc())
            return redirect(url_for('UploadView.upload'))