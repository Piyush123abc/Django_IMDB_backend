from watchlist1.models import WatchList,StreamPlatform,Review
from watchlist1.api.serializer import WatchListSerializer,StreamPlatfromSerializer,ReviewSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.views import APIView
from rest_framework import viewsets
from rest_framework import generics
from django.shortcuts import get_object_or_404
from rest_framework.exceptions import ValidationError
from watchlist1.api.permissions import ReviewUserOrReadOnly
from rest_framework.permissions import IsAuthenticated
from rest_framework.throttling import UserRateThrottle
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
# from rest_framework import mixins


# class StreamPlatformVS(viewsets.ViewSet):
#     def list(self, request):
#         queryset = StreamPlatform.objects.all()
#         serializer = StreamPlatfromSerializer(queryset, many=True,context={'request': request})
#         return Response(serializer.data)

#     def retrieve(self, request, pk=None):
#         queryset = StreamPlatform.objects.all()
#         user = get_object_or_404(queryset, pk=pk)
#         serializer = StreamPlatfromSerializer(user,context={'request': request})
#         return Response(serializer.data)


from watchlist1.api.pagination import (
    WatchListPageNumberPagination,
    WatchListLimitOffsetPagination,
    WatchListCursorPagination
)





class WatchListGV(generics.ListAPIView):
    serializer_class=WatchListSerializer
    queryset=WatchList.objects.all()
    # pagination_class = WatchListPageNumberPagination
    # pagination_class = WatchListLimitOffsetPagination
    pagination_class = WatchListCursorPagination
     
class ReviewUser(generics.ListCreateAPIView):

    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['review_user__username']
    ordering_fields = ['rating', 'created_at']
    # permission_classes=[IsAuthenticated]
    # def get_queryset(self):
    #     username1=self.request.query_params.get('username',None)
    #     return Review.objects.filter(review_user__username=username1) 

class StreamPlatformVS(viewsets.ModelViewSet):
    queryset=StreamPlatform.objects.all()
    serializer_class=StreamPlatfromSerializer






class ReviewCreate(generics.CreateAPIView):
    throttle_classes = [UserRateThrottle]
    serializer_class=ReviewSerializer
    queryset = Review.objects.all()
    permission_classes=[IsAuthenticated]
    def perform_create(self, serializer):
        pk=self.kwargs.get('pk')
        mov=WatchList.objects.get(pk=pk)
        
        user=self.request.user
        review_queryset=Review.objects.filter(watchlist=mov,review_user=user)
        
        if review_queryset.exists():
            raise ValidationError("hey toh wapis kyu same movie ko review kar raha")
        if mov.avg_rating==0:
            mov.avg_rating=serializer.validated_data['rating']
        else:
            mov.avg_rating=(mov.avg_rating*mov.number_rating+serializer.validated_data['rating'])/(1+mov.number_rating)
        mov.number_rating += 1
        mov.save()
        
        serializer.save(watchlist=mov)
       
       
class ReviewList(generics.ListCreateAPIView):

 #   queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes=[IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['review_user__username']
    def get_queryset(self):
        pk=self.kwargs['pk']
        return Review.objects.filter(watchlist=pk) 
    
class ReviewDetail(generics.RetrieveUpdateDestroyAPIView):
    
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes=[ReviewUserOrReadOnly]


# class ReviewDetail(mixins.RetrieveModelMixin,
#                    mixins.DestroyModelMixin,
#                    mixins.UpdateModelMixin,
#                    generics.GenericAPIView):
    
#     queryset = Review.objects.all()
#     serializer_class = ReviewSerializer

#     def get(self, request, *args, **kwargs):
#         return self.retrieve(request, *args, **kwargs)
    
#     def delete(self, request, *args, **kwargs):
#         return self.destroy(request, *args, **kwargs)
    
#     def put(self, request, *args, **kwargs):
#         return self.update(request, *args, **kwargs)

# class ReviewList(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
#     queryset=Review.objects.all()
#     serializer_class=ReviewSerializer
    
#     def get(self,request,*args,**kwargs):
#         return self.list(request,*args,**kwargs)
    
    
#     def post(self,request,*args,**kwargs):
#         return self.create(request,*args,**kwargs)


class WatchLists(APIView):
    def get(self,request):
        movie=WatchList.objects.all()
        serialized=WatchListSerializer(movie,many=True)
        return Response(serialized.data)
    def post(self,request): 
        seria=WatchListSerializer(data=request.data)
        if seria.is_valid():
            seria.save()
            return Response(seria.data)
        else:
            return Response(seria.errors)
        
class WatchListDetails(APIView):
    def get(self,request,pk):
        try:
            mov=WatchList.objects.get(pk=pk)
        except:
            return Response({'Error':'movie not found'},status=status.HTTP_404_NOT_FOUND)
        
        serialized=WatchListSerializer(mov)
        return Response(serialized.data)
    def put(self,request,pk):
        mov=WatchList.objects.get(pk=pk)
        seria=WatchListSerializer(mov,data=request.data)
        if seria.is_valid():
            seria.save()
            return Response(seria.data)
        else:
            return Response(seria.errors,status=status.HTTP_400_BAD_REQUEST)
    def delete(self,request,pk):
        mov=WatchList.objects.get(pk=pk)
        mov.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
        
        #streamsite
        
        
        
class StreamPlatformList(APIView):
    def get(self,request):
        movie=StreamPlatform.objects.all()
        serialized=StreamPlatfromSerializer(movie,many=True,context={'request': request})
        return Response(serialized.data)
    def post(self,request): 
        seria=StreamPlatfromSerializer(data=request.data)
        if seria.is_valid():
            seria.save()
            return Response(seria.data)
        else:
            return Response(seria.errors)
        
class StreamPlatformDetails(APIView):
    def get(self,request,pk):
        try:
            mov=StreamPlatform.objects.get(pk=pk)
        except:
            return Response({'Error':'movie not found'},status=status.HTTP_404_NOT_FOUND)
        
        serialized=StreamPlatfromSerializer(mov,context={'request': request})
        return Response(serialized.data)
    def put(self,request,pk):
        mov=StreamPlatform.objects.get(pk=pk)
        seria=StreamPlatfromSerializer(mov,data=request.data)
        if seria.is_valid():
            seria.save()
            return Response(seria.data)
        else:
            return Response(seria.errors,status=status.HTTP_400_BAD_REQUEST)
    def delete(self,request,pk):
        mov=StreamPlatform.objects.get(pk=pk)
        mov.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
                
#REVIEW

# class ReviewLists(APIView):
#     def get(self,request):
#         re=Review.objects.all()
#         serialized=ReviewSerializer(re,many=True)
#         return Response(serialized.data)
#     def post(self,request): 
#         seria=ReviewSerializer(data=request.data)
#         if seria.is_valid():
#             seria.save()
#             return Response(seria.data)
#         else:
#             return Response(seria.errors)
        
# class ReviewDetails(APIView):
#     def get(self,request,pk):
#         try:
#             mov=WatchList.objects.get(pk=pk)
#         except:
#             return Response({'Error':'movie not found'},status=status.HTTP_404_NOT_FOUND)
        
#         serialized=WatchListSerializer(mov)
#         return Response(serialized.data)
#     def put(self,request,pk):
#         mov=WatchList.objects.get(pk=pk)
#         seria=WatchListSerializer(mov,data=request.data)
#         if seria.is_valid():
#             seria.save()
#             return Response(seria.data)
#         else:
#             return Response(seria.errors,status=status.HTTP_400_BAD_REQUEST)
#     def delete(self,request,pk):
#         mov=WatchList.objects.get(pk=pk)
#         mov.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
                
        
        
        
        
        
        
        
        
        
        
        
        
        

# @api_view(['GET','POST'])
# def movie_list(request):
#     if request.method=='GET':
#         movie=Movie.objects.all()
#         serialized=MovieSerializer(movie,many=True)
#         return Response(serialized.data)
#     if request.method =='POST':
#         seria=MovieSerializer(data=request.data)
#         if seria.is_valid():
#             seria.save()
#             return Response(seria.data)
#         else:
#             return Response(seria.errors)
        

# @api_view(['GET','PUT','DELETE'])
# def movie_details(request,pk):
#     if request.method=='GET':
#         try:
#             mov=Movie.objects.get(pk=pk)
#         except:
#             return Response({'Error':'movie not found'},status=status.HTTP_404_NOT_FOUND)
        
#         serialized=MovieSerializer(mov)
#         return Response(serialized.data)
    
#     if request.method=='PUT':
#         mov=Movie.objects.get(pk=pk)
#         seria=MovieSerializer(mov,data=request.data)
#         if seria.is_valid():
#             seria.save()
#             return Response(seria.data)
#         else:
#             return Response(seria.errors,status=status.HTTP_400_BAD_REQUEST)
    
                    
#     if request.method=='DELETE':
#         mov=Movie.objects.get(pk=pk)
#         mov.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
    