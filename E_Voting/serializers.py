from rest_framework import serializers
from .models import Voter, Election, Candidate, Vote
from django.contrib.auth import authenticate


class VoterRegisterationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Voter
        fields = ['nin', 'full_name', 'password']

    def create(self, validated_data):
        voter = Voter.objects.create_user(
            nin = validated_data['nin'],
            full_name = validated_data['full_name'],
            password = validated_data['password']
        )
        return voter
    
class VoterLoginSerializer(serializers.Serializer):
        nin = serializers.CharField()
        password = serializers.CharField(write_only=True)

        def validate(self, data):
            nin = data.get('nin')
            password = data.get('password')

            if nin and password:
                voter = authenticate(nin=nin, password=password)
                if voter is None:
                    raise serializers.ValidationError('Invalid NIN or password')
            else:
                raise serializers.ValidationError('Both NIN and password are required')

            data['voter'] = voter
            return data

class ElectionSerializer(serializers.ModelSerializer):
     class Meta:
          model = Election
          fields = '__all__'

class CandidateSerializer(serializers.ModelSerializer):
     class Meta:
          model = Candidate
          fields = '__all__'

class VoteSerializer(serializers.ModelSerializer):
     class Meta:
          model = Vote
          fields = '__all__'
    