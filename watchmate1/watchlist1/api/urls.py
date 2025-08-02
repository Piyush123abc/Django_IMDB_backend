
from watchlist1.api.views import WatchListDetails,WatchLists,StreamPlatformList,StreamPlatformDetails,ReviewList,ReviewDetail,ReviewCreate,StreamPlatformVS
from watchlist1.api.views import ReviewUser,WatchListGV
from django.urls import path,include
from rest_framework.routers import DefaultRouter

router=DefaultRouter()
router.register('stream',StreamPlatformVS,basename='StreamPlatform')

urlpatterns = [
    # Movie endpoints
    path('movies/', WatchListGV.as_view(), name='movie-list'),
    path('movies/<int:pk>/', WatchListDetails.as_view(), name='movie-detail'),

    # Stream platform endpoints
    # path('platforms/', StreamPlatformList.as_view(), name='platform-list'),
    # path('platforms/<int:pk>/', StreamPlatformDetails.as_view(), name='platform-detail'),
    path('',include(router.urls)),
    #review
    #path('reviews/',ReviewList.as_view(),name='review_list'),
   
    # path('')
    path('<int:pk>/review-create',  ReviewCreate.as_view(),name='review-create' ),
    path('<int:pk>/review',ReviewList.as_view(),name='review_list'),
    path('reviews/<int:pk>/',ReviewDetail.as_view(),name='review_list'),
    path('reviewUser/',ReviewUser.as_view(),name='review_user')
    
    
    
]   