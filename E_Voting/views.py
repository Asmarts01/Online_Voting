from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.generics import CreateAPIView, ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.authtoken.models import Token
from rest_framework.permissions import AllowAny
from .permissions import IsAdminOrReadOnly, IsVoter # HasNotVoted
from drf_yasg.utils import swagger_auto_schema

from .models import Voter, Election, Candidate, Vote
from .serializers import (
    VoterRegisterationSerializer,
    VoterLoginSerializer,
    ElectionSerializer,
    CandidateSerializer,
    VoteSerializer,
)

# Create your views here.
def api_root(request):
    return Response({
        'voter_registration': '/api/register/',
        'voter_login': '/api/login/',
        'elections': '/api/elections/',
        'candidates': '/api/candidates/',
        'cast_vote': '/api/vote/',
    })

class VoterRegisterationView(CreateAPIView):
    serializer_class = VoterRegisterationSerializer
    permission_classes = [AllowAny]

    @swagger_auto_schema(
        request_body=VoterRegisterationSerializer,
        responses={201: "Voter registered successfully", 400: "Bad Request"}
    )
    def post(self, request):
        return Response({
            "message": "Voter registered successfully"
        })
class VoterLoginView(APIView):
    serializer = VoterLoginSerializer
    permission_classes = [AllowAny]

    @swagger_auto_schema(
        request_body=VoterLoginSerializer,
        responses={200: "Login successful", 400: "Invalid NIN or password"}
    )

    def post(self, request):
        serializer = self.serializer(data = request.data)
        serializer.is_valid(raise_exception=True)

        voter = serializer.validated_data['voter']
        token, created = Token.objects.get_or_create(user=voter)

        return Response({
            "message": 'Login successful',
            "token": token.key,
            "nin" : voter.nin,
        })
    
class ElectionListCreateView(ListCreateAPIView):
    queryset = Election.objects.all()
    serializer_class = ElectionSerializer
    permission_classes = [IsAdminOrReadOnly]

    @swagger_auto_schema(
        responses={200: ElectionSerializer(many=True)}
    )
    def post(self, request):
        return Response({
            "message": "Election created successfully"
        })

class ElectionDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Election.objects.all()
    serializer_class = ElectionSerializer
    permission_classes = [IsAdminOrReadOnly]

class CandidateListView(ListCreateAPIView):
    queryset = Candidate.objects.all()
    serializer_class = CandidateSerializer
    permission_classes = [IsAdminOrReadOnly]

    @swagger_auto_schema(
        responses={200: CandidateSerializer(many=True)}
    )
    def post(self, request):
        return Response({
            "message": "Candidate created successfully"
        })

class CandidateDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Candidate.objects.all()
    serializer_class = CandidateSerializer
    permission_classes = [IsAdminOrReadOnly]

class CastVoteView(APIView):
    permission_classes = [IsVoter]

    @swagger_auto_schema(
        request_body=VoteSerializer,
        responses={201: "Vote cast successfully", 400: "Bad Request"}
    )

    def post(self, request):
        voter = request.user
        candidate_id = request.data.get("candidate")
        election_id = request.data.get("election")

        # Check if the voter has already voted in this election
        if Vote.objects.filter(voter=voter, election_id=election_id).exists():
            return Response({"message": "You have already voted in this election."}, status=status.HTTP_400_BAD_REQUEST)
        
        vote = vote.objects.create(
            voter = voter,
            candidate_id = candidate_id,
            election_id = election_id
        )

        return Response({"message": "Vote cast successfully."}, status=status.HTTP_201_CREATED)


class ElectionResultsView(APIView):
    permission_classes = [AllowAny]

    @swagger_auto_schema(
        responses={200: "Election results retrieved successfully", 400: "Bad Request"}
    )

    def get(self, request, election_id):
        candidates = Candidate.objects.filter(election_id = election_id)

        results = []
        for candidate in candidates:
            vote_count = Vote.objects.filter(candidate=candidate).count()
            results.append({
                "candidate": candidate.full_name,
                "votes": vote_count
            })

        return Response({
            "results": results
        })