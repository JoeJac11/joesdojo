from django.shortcuts import render
from django.http import HttpResponse
from django.http import JsonResponse
from django.shortcuts import render
from django.template import loader
from .models import PowerCell
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status


def index(request):
    return render(request, "home/index.html", {"value": ""})

@api_view(['POST'])
def activateCell(request):
    cell = PowerCell.objects.get(id = request.data.get('cellId'))
    print(cell)
    if cell:
        activeCells = list(PowerCell.objects.filter(active=True))
        if len(activeCells) >= 4:
            for pCell in activeCells:
                pCell.active = False
                pCell.save()
            return Response({"message": "Too many Power Cells resetting system"})
        else:
            if cell.active:
                return Response({"message": "Cell already in use"})
            else:
                activeCells.append(cell)
                accumulator = sum(pCell.value for pCell in activeCells)
                if accumulator < 100:
                    cell.active = True
                    cell.save()
                    return Response({"message": f"Power Cell added new accumulator value = {accumulator}"})
                elif accumulator == 100:
                    cell.active = True
                    cell.save()
                    return Response({"message": "Power successfully restored"})
                else:
                    for pCell in activeCells:
                        pCell.active = False
                        pCell.save()
                    return Response({"message": "Potential overload detected. Resetting system"})

        return Response({"message": f"Power Cell id: {cell_id} status: {cell.active}"})
    else:
        return Response({"message": f"Power Cell not found"}) 

def powerLevel(request):
    activeCells = list(PowerCell.objects.filter(active=True))
    accumulator = sum(pCell.value for pCell in activeCells)
    template = loader.get_template("DND/index.html")
    context = {"accumulator": accumulator}
    return render(request, "DND/index.html", context)

def getProgress(request):
    activeCells = list(PowerCell.objects.filter(active=True))
    accumulator = sum(pCell.value for pCell in activeCells)
    return JsonResponse({'percentage': accumulator, 'slots': len(activeCells), 'overload': accumulator == 0})
