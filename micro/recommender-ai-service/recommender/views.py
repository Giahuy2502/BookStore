import os
import requests
from collections import Counter
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import RecommendationLog

BOOK_SERVICE_URL = os.getenv('BOOK_SERVICE_URL', 'http://localhost:8003/api/books')
RATING_SERVICE_URL = os.getenv('COMMENT_RATE_SERVICE_URL', 'http://localhost:8010/api/ratings')

@api_view(['GET'])
def recommend(request, customer_id):
    books = requests.get(f"{BOOK_SERVICE_URL}/", timeout=5).json()
    ratings = requests.get(f"{RATING_SERVICE_URL}/", timeout=5).json()

    score = Counter()
    for r in ratings:
        if int(r.get('rating', 0)) >= 4:
            score[int(r['book_id'])] += int(r.get('rating', 0))

    ranked_ids = [book_id for book_id, _ in score.most_common(5)]
    recommended = [b for b in books if b.get('id') in ranked_ids]
    if not recommended:
        recommended = books[:5]

    RecommendationLog.objects.create(customer_id=customer_id, source='top_rated')
    return Response({'customer_id': customer_id, 'recommendations': recommended})
