from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import PowerLine

from .forms import PowerLineForm

def index(request):
    return render(request, 'networks/map.html')

def powerlines_geojson(request):
    lines = PowerLine.objects.all()
    features = []

    for line in lines:
        features.append({
            "type": "Feature",
            "properties": {
                "name": line.name,
                "voltage": line.voltage,
                "condition": line.condition,
                "last_service": str(line.last_service),
            },
            "geometry": {
                "type": "LineString",
                "coordinates": [[coord[1], coord[0]] for coord in line.coordinates]  # Leaflet: [lon, lat]
            }
        })

    return JsonResponse({
        "type": "FeatureCollection",
        "features": features
    })
def add_line(request):
    if request.method == 'POST':
        form = PowerLineForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('map')  # после добавления — возвращаемся на карту
    else:
        form = PowerLineForm()
    return render(request, 'networks/add_line.html', {'form': form})