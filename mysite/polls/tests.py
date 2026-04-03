from django.test import TestCase

# Create your tests here.
from django.urls import reverse
from .models import Question, Choice
from django.utils import timezone

class QuestionModelTests(TestCase):

    def test_question_creation(self):
        """Question should be created and stored in DB"""
        q = Question.objects.create(question_text="Test Question?", pub_date=timezone.now())
        self.assertEqual(q.question_text, "Test Question?")
        self.assertEqual(str(q), "Test Question?")

class PollsViewTests(TestCase):

    def setUp(self):
        self.q = Question.objects.create(question_text="Favorite color?", pub_date=timezone.now())
        Choice.objects.create(question=self.q, choice_text="Red", votes=0)
        Choice.objects.create(question=self.q, choice_text="Blue", votes=0)

    def test_index_view(self):
        """Index page loads correctly and shows questions"""
        response = self.client.get(reverse('polls:index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Favorite color?")

    def test_detail_view(self):
        """Detail page shows question text"""
        response = self.client.get(reverse('polls:detail', args=(self.q.id,)))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Favorite color?")

    def test_vote_view(self):
        """Voting increments choice votes"""
        choice = self.q.choice_set.first()
        response = self.client.post(reverse('polls:vote', args=(self.q.id,)), {'choice': choice.id})
        self.assertEqual(response.status_code, 302)  # Redirect after voting
        choice.refresh_from_db()
        self.assertEqual(choice.votes, 1)
