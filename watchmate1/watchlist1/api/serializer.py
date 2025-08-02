from rest_framework import serializers
from watchlist1.models import WatchList,StreamPlatform,Review



    
        
class ReviewSerializer(serializers.ModelSerializer):
    review_user=serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model=Review
        #fields='__all__'
        exclude = ['watchlist']


class WatchListSerializer(serializers.ModelSerializer):
    #reviews=ReviewSerializer(many=True,read_only=True)
    class Meta:
        model=WatchList
        fields="__all__"
        
class StreamPlatfromSerializer(serializers.ModelSerializer):
    watchlist=WatchListSerializer(many=True,read_only=True)
    # watchlist=serializers.StringRelatedField(many=True)
    # watchlist=serializers.HyperlinkedRelatedField(many=True,
    #                                               read_only=True,
    #                                               view_name="movie-detail")
    
    class Meta:
        model=StreamPlatform
        fields='__all__'
  

        




# class WatchListSerializer(serializers.ModelSerializer):
#     # len_nam=serializers.SerializerMethodField()
#     class Meta:
#         model=WatchList
#         fields="__all__"

    # def get_len_nam(self,object):
    #     return len(object.name)
    
    # def validate(self,data):
    #     if data['name']==data['description']:
    #         raise serializers.ValidationError("name and description cant be same ")
    #     else:
    #         return data
        
        
    # def validate_name(self,value):
    #     if len(value)<2:
    #         raise serializers.ValidationError("...")
    #     else :
    #         return value




# def name1_len(value):
#     if(len(value)<3):
#         raise serializers.ValidationError("name is too short")
#     else:
#         return value
    


# class MovieSerializer(serializers.Serializer):
#     id=serializers.IntegerField(read_only=True)
#     name=serializers.CharField(validators=[name1_len])
#     description=serializers.CharField()
#     active=serializers.BooleanField()
    
#     def create(self, validated_data):
#         return Movie.objects.create(**validated_data)
    
#     def update(self, instance, validated_data):
#         instance.name=validated_data.get('name',instance.name)
#         instance.description=validated_data.get('description',instance.description)
#         instance.active=validated_data.get('active',instance.active)
#         instance.save()
#         return instance
    
#     def validate(self,data):
#         if data['name']==data['description']:
#             raise serializers.ValidationError("name and description cant be same ")
#         else:
#             return data
        
        
#      def validate_name(self,value):
#          if len(value)<2:
#              raise serializers.ValidationError("...")
#          else :
#              return value