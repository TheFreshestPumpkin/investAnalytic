from django.urls import path
from .views.auth_views import login_view
from .views.portfolio_views import portfolio_page
from .views.market_views import top_companies_page, add_to_portfolio
from .views.pages_views import home_page
from .views.portfolio_views import add_manual_position
from .views.transaction_views import transaction_history
from .views.portfolio_views import sell_position
from .views.auth_views import (
    login_view,
    register_view,
    logout_view,
    profile_view
)

urlpatterns = [
    path('login/', login_view, name='login'),
    path('register/', register_view, name='register'),
    path('profile/', profile_view, name='profile'),
    path('portfolio/', portfolio_page, name='portfolio_page'),
    path('top/', top_companies_page, name='top_companies'),
    path('', home_page, name='home'),
    path('transactions/', transaction_history, name='transactions'),

    path('add/<str:ticker>/', add_to_portfolio, name='add_to_portfolio'),
    path('add-manual/', add_manual_position, name='add_manual'),
    path('sell/', sell_position, name='sell_position'),
    path('logout/', logout_view, name='logout'),
]