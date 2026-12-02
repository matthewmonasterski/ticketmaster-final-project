import requests
from datetime import datetime
from django.shortcuts import render, redirect
from .models import SavedEvent
from .API_key import API_KEY
from .forms import NoteForm

def get_events(genre, city):
    # Same pattern as get_random_users() in the "How to use requests" slides
    try:
        url = "https://app.ticketmaster.com/discovery/v2/events.json"
        params = {
            "apikey": API_KEY,
            "classificationName": genre,
            "city": city,
            "sort": "date,asc",
        }
        response = requests.get(url, params=params)
        response.raise_for_status()   # Raise an exception for 4xx and 5xx errors
        data = response.json()        # Turn the JSON into a Python dictionary
        return data
    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")
        return None                   # None means "the request failed"
def pick_image(images):
    # Loop through the images and return the first wide one
    for image in images:
        if image.get("ratio") == "16_9" and image.get("width", 0) >= 500:
            return image["url"]
    # No wide image found, so use the first one
    return images[0]["url"]

def format_date(local_date):
    # "2026-12-04" -> "Fri Dec 04 2026" (same look as HW4's toDateString())
    date = datetime.strptime(local_date, "%Y-%m-%d")
    return date.strftime("%a %b %d %Y")


def format_time(local_time):
    # "19:30:00" -> "7:30 PM" (same steps as HW4's formatTime)
    if local_time is None:
        return "Time TBA"
    parts = local_time.split(":")   # ["19", "30", "00"]
    hours = int(parts[0])           # "19" -> 19 (text to number)
    minutes = parts[1]              # "30"

    ampm = "AM"
    if hours >= 12:
        ampm = "PM"
    if hours > 12:
        hours = hours - 12          # 19 -> 7
    if hours == 0:
        hours = 12                  # midnight -> 12 AM
    return f"{hours}:{minutes} {ampm}"


def parse_event(event):

    venue = event["_embedded"]["venues"][0]
    start = event["dates"]["start"]

    return {
        "id": event["id"],
        "name": event["name"],
        "image": pick_image(event["images"]),
        "date": format_date(start["localDate"]),
        "time": format_time(start.get("localTime")),
        "venue": venue["name"],
        "city": venue["city"]["name"],
        "state": venue.get("state", {}).get("name", ""),
        "address": venue.get("address", {}).get("line1", ""),
        "url": event["url"],
    }
def index(request):
    context = {}

    if request.method == 'POST':
        genre = request.POST['genre']
        city = request.POST['city']
        context['genre'] = genre
        context['city'] = city

        if genre == '' or city == '':
            context['error'] = 'Search term cannot be empty. Please enter a search term.'
        else:
            data = get_events(genre, city)

            if data is None:
                context['error'] = 'Something went wrong contacting Ticketmaster. Please try again.'
            elif '_embedded' in data:
                events = []
                for event in data['_embedded']['events']:
                    events.append(parse_event(event))
                context['events'] = events
            else:
                context['no_results'] = True

    return render(request, 'ticketmaster/index.html', context)

def save_event(request):
    # Create: save the event from the card the user clicked
    if request.method == 'POST':
        event_id = request.POST.get('event_id')

        # Don't save the same event twice
        already_saved = SavedEvent.objects.filter(event_id=event_id)
        if not already_saved:
            SavedEvent.objects.create(
                event_id=event_id,
                name=request.POST.get('name'),
                image=request.POST.get('image'),
                date=request.POST.get('date'),
                time=request.POST.get('time'),
                venue=request.POST.get('venue'),
                city=request.POST.get('city'),
                state=request.POST.get('state'),
                address=request.POST.get('address'),
                url=request.POST.get('url'),
            )

    return redirect('saved_events')


def saved_events(request):
    # Read: get every saved event, newest first
    events = SavedEvent.objects.order_by('-saved_at')
    context = {'events': events}
    return render(request, 'ticketmaster/saved.html', context)

def edit_note(request, event_id):
    # Update: edit the note on one saved event
    event = SavedEvent.objects.get(id=event_id)

    # instance=event fills the form with this event's current note,
    # and makes form.save() update this row instead of creating a new one
    form = NoteForm(request.POST or None, instance=event)

    if request.method == 'POST':
        if form.is_valid():
            form.save()
            return redirect('saved_events')

    context = {'form': form, 'event': event}
    return render(request, 'ticketmaster/edit.html', context)

def delete_event(request, event_id):
    # Delete: remove one saved event
    if request.method == 'POST':
        event = SavedEvent.objects.get(id=event_id)
        event.delete()
    return redirect('saved_events')