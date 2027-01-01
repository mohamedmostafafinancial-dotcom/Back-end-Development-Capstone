from django.test import TestCase
from django.contrib.auth.models import User
from .models import Concert,ConcertAttending
from unittest.mock import patch

class ConcertTests(TestCase):
    def test_rsvp(self):
        c=Concert.objects.create(concert_name="Horizon",duration=2,city="London")
        self.assertEqual(self.client.get("/concerts/").status_code,302)
        user=User.objects.create_user("guest",password="test-only-fixture")
        self.assertTrue(self.client.login(username=user.username,password="test-only-fixture"))
        self.assertContains(self.client.get("/concerts/"),"Horizon")
        for value in ["Attending","Not Attending"]:
            self.assertRedirects(self.client.post("/concert_attendee/",{"concert_id":c.pk,"attendee_choice":value}),"/concerts/")
            self.assertEqual(ConcertAttending.objects.get(user=user).attending,value)
        self.assertEqual(self.client.post("/concert_attendee/",{"concert_id":c.pk,"attendee_choice":"invalid"}).status_code,400)
    @patch("concert.views.requests.get")
    def test_unavailable(self,get):
        from requests import Timeout
        get.side_effect=Timeout()
        self.assertEqual(self.client.get("/songs/").status_code,503)

    def test_band_story(self):
        page = self.client.get("/")
        self.assertContains(page, "won the seventh season")
        self.assertContains(page, "best-selling")

    @patch("concert.views.requests.get")
    def test_catalogue_navigation(self, get):
        get.return_value.json.return_value = {"songs": [{"id": 1, "title": "Horizon", "lyrics": "Sky"}]}
        for url in ("/songs", "/songs/"):
            self.assertContains(self.client.get(url), "Lyrics · Horizon")
        get.return_value.json.return_value = [
            {"id": n, "pic_url": "https://dummyimage.com/1", "event_city": "Cairo"} for n in (1, 2)
        ]
        for url in ("/photos", "/photos/"):
            page = self.client.get(url)
            self.assertContains(page, "carousel-item active", count=1)
            self.assertContains(page, "Photo 2 of 2")
