from django.urls import path
from . import views
from . import views_ads
from . import views_recipes

app_name = 'dashboard'

urlpatterns = [
    # Dashboard principal
    path('', views.dashboard_home, name='home'),
    
    # Gestion des QR codes
    path('qr-codes/', views.qr_codes_management, name='qr_codes'),
    path('qr-codes/create/', views.create_qr_code, name='create_qr_code'),
    path('qr-codes/<uuid:qr_code_id>/edit/', views.edit_qr_code, name='edit_qr_code'),
    path('qr-codes/delete-all/', views.delete_all_qr_codes, name='delete_all_qr_codes'),
    path('qr-codes/<uuid:qr_code_id>/delete/', views.delete_qr_code, name='delete_qr_code'),
    path('qr-codes/<uuid:qr_code_id>/generate/', views.generate_qr_code_image, name='generate_qr_code'),
    path('qr-codes/<uuid:qr_code_id>/download/', views.download_qr_code, name='download_qr_code'),
    path('qr-codes/bulk-generate/', views.bulk_generate_qr_codes, name='bulk_generate_qr_codes'),
    path('qr-codes/bulk-status/', views.bulk_set_qr_status, name='bulk_set_qr_status'),
    path('qr-codes/bulk-points/', views.bulk_set_qr_points, name='bulk_set_qr_points'),
    path('qr-codes/export-csv/', views.export_codes_csv, name='export_codes_csv'),
    path('qr-codes/export-txt/', views.export_codes_txt, name='export_codes_txt'),
    path('laser/', views.laser_print_page, name='laser_print'),
    path('laser/download-sender/', views.download_laser_sender, name='download_laser_sender'),
    path('laser/download-exe/', views.download_laser_exe, name='download_laser_exe'),
    path('qr-codes/generate-batch/', views.batch_generation_page, name='batch_generation_page'),
    path('qr-codes/generate-batch/process/', views.generate_batch_qr_codes, name='generate_batch_qr_codes'),
    path('games/loyalty-bonus/', views.loyalty_bonus_status, name='loyalty_bonus_status'),
    path('mystery-box/available/', views.mystery_box_available, name='mystery_box_available'),
    path('mystery-box/open/', views.open_mystery_box, name='open_mystery_box'),
    path('mystery-box/history/', views.mystery_box_history, name='mystery_box_history'),
    path('mystery-box/stats/', views.mystery_box_stats, name='mystery_box_stats'),
    path('vendors/available/', views.available_vendors, name='available_vendors'),
    path('vendors/search/', views.search_vendors, name='search_vendors'),
    
    # Gestion des utilisateurs
    path('users/', views.users_management, name='users'),
    path('export/users/', views.export_users_csv, name='export_users'),
    
    # Analytics
    path('analytics/', views.analytics, name='analytics'),
    path('analytics/export/', views.export_analytics_csv, name='export_analytics'),
    
    # Demandes d'échange
    path('exchanges/', views.exchange_requests, name='exchanges'),
    path('exchanges/<uuid:exchange_id>/update-status/', views.update_exchange_status, name='update_exchange_status'),
    
    # Gestion des vendeurs
    path('vendors/', views.vendors_management, name='vendors'),
    path('vendors/create/', views.create_vendor, name='create_vendor'),
    path('vendors/create-from-existing/', views.create_vendor_from_existing_user, name='create_vendor_from_existing'),
    path('vendors/search-users/', views.search_users_for_vendor, name='search_users_for_vendor'),
    path('vendors/map/', views.vendors_map, name='vendors_map'),
    path('vendors/<uuid:vendor_id>/update-status/', views.update_vendor_status, name='update_vendor_status'),
    path('vendors/<uuid:vendor_id>/update-location/', views.update_vendor_location, name='update_vendor_location'),
    
    # Gestion des jeux
    path('games/', views.games_management, name='games'),
    
    # Gestion des tokens d'échange
    path('exchange-tokens/', views.exchange_tokens_management, name='exchange_tokens'),
    path('exchange-tokens/cleanup/', views.cleanup_expired_tokens, name='cleanup_expired_tokens'),
    path('api/token-stats/', views.token_stats_api, name='token_stats_api'),
    
    # Gestion des grands prix
    path('grand-prix/', views.grand_prix_management, name='grand_prix'),
    path('grand-prix/<uuid:grand_prix_id>/', views.grand_prix_detail, name='grand_prix_detail'),

    # Pronostics Coupe du Monde
    path('world-cup/', views.world_cup_management, name='world_cup'),
    path('world-cup/matches/', views.world_cup_matches_list, name='world_cup_matches'),
    path('world-cup/bracket/api/', views.world_cup_bracket_api, name='world_cup_bracket_api'),
    path('world-cup/bracket/reset/', views.world_cup_bracket_reset, name='world_cup_bracket_reset'),
    path('world-cup/sync/', views.world_cup_sync_matches, name='world_cup_sync'),
    path('world-cup/create/', views.create_world_cup_match, name='world_cup_create'),
    path('world-cup/predictions/', views.world_cup_predictions_list, name='world_cup_predictions'),
    path('world-cup/<uuid:match_id>/', views.world_cup_match_detail, name='world_cup_match_detail'),
    path('world-cup/<uuid:match_id>/edit/', views.edit_world_cup_match, name='world_cup_edit'),
    path('world-cup/<uuid:match_id>/delete/', views.delete_world_cup_match, name='world_cup_delete'),
    
    # Nouvelles fonctionnalités
    path('qr-codes-analytics/', views.qr_codes_analytics, name='qr_codes_analytics'),
    path('system-health/', views.system_health, name='system_health'),
    path('system-health/clear-cache/', views.clear_system_cache, name='clear_system_cache'),
    path('system-health/download-log/', views.download_system_log, name='download_system_log'),
    path('bulk-operations/', views.bulk_operations, name='bulk_operations'),
    
    # Gestion des publicités vidéo
    path('advertisements/', views_ads.advertisements_management, name='advertisements'),
    path('advertisements/create/', views_ads.create_advertisement, name='create_advertisement'),
    path('advertisements/<uuid:ad_id>/toggle/', views_ads.toggle_advertisement_status, name='toggle_advertisement_status'),
    path('advertisements/<uuid:ad_id>/delete/', views_ads.delete_advertisement, name='delete_advertisement'),
    path('banner/', views_ads.home_banner_settings, name='home_banner'),

    # Vidéos Recettes (indépendantes des pubs d'accueil)
    path('recipes/', views_recipes.recipes_management, name='recipes'),
    path('recipes/create/', views_recipes.create_recipe, name='create_recipe'),
    path('recipes/<uuid:recipe_id>/toggle/', views_recipes.toggle_recipe_status, name='toggle_recipe_status'),
    path('recipes/<uuid:recipe_id>/delete/', views_recipes.delete_recipe, name='delete_recipe'),
]

