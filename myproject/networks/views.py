from django.shortcuts import render, redirect, get_object_or_404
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
                "id": line.id,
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
            return redirect('map')
    else:
        form = PowerLineForm()
    return render(request, 'networks/add_line.html', {'form': form})

def edit_line(request, pk):
    line = get_object_or_404(PowerLine, pk=pk)
    if request.method == 'POST':
        form = PowerLineForm(request.POST, instance=line)
        if form.is_valid():
            form.save()
            return redirect('map')
    else:
        form = PowerLineForm(instance=line)
    return render(request, 'networks/edit_line.html', {'form': form})
