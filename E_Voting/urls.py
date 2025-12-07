from django.urls import path
from .views import (
    Online_Voting_root,
    VoterRegisterationView,
    VoterLoginView,
    ElectionListCreateView,
    ElectionDetailView,
    CandidateListView,
    CandidateDetailView,
    CastVoteView,
    ElectionResultsView,
)

urlpatterns = [
    path('', Online_Voting_root, name='Online_Voting-root'),
    path('register/', VoterRegisterationView.as_view(), name='voter-register'),
    path('login/', VoterLoginView.as_view(), name='voter-login'),
    
    path('elections/', ElectionListCreateView.as_view(), name='election-list'),
    path('elections/<int:pk>/', ElectionDetailView.as_view(), name='election-detail'),
    path('candidates/', CandidateListView.as_view(), name='candidate-list'),
    path('candidates/<int:pk>/', CandidateDetailView.as_view(), name='candidate-detail'),
    path('vote/', CastVoteView.as_view(), name='cast-vote'),
    path('vote/<int:election_id>/', CastVoteView.as_view(), name='cast-vote-election'),
    path('results/', ElectionResultsView.as_view(), name='election-results'),
    path('results/<int:election_id>/', ElectionResultsView.as_view(), name='election-results'),

]