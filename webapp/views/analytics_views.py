"""
Analytics views for data visualization and insights.
"""

from flask_appbuilder import BaseView, expose, has_access
from collections import Counter
from webapp import models


class GenreDistributionView(BaseView):
    """View for displaying genre distribution pie chart."""
    
    route_base = "/genre_distribution"
    default_view = "chart"
    
    @expose("/")
    @has_access
    def chart(self):
        """Display genre distribution as a pie chart."""
        from webapp.app import db
        
        # Get all genre entries
        genre_query = db.session.query(
            models.SongGenre.genre
        ).all()
        
        if not genre_query:
            return self.render_template(
                "genre_distribution.jinja",
                has_data=False
            )
        
        # Count genre occurrences
        genre_counts = Counter(row.genre for row in genre_query)
        
        # Prepare data for chart
        genres = list(genre_counts.keys())
        counts = list(genre_counts.values())
        
        return self.render_template(
            "genre_distribution.jinja",
            has_data=True,
            genres=genres,
            counts=counts,
            total_songs=sum(counts)
        )