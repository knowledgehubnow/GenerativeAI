from django.shortcuts import render
from openai import OpenAI
from django.conf import settings
import requests
from django.http import JsonResponse
from .rag_pipeline import get_rag_answer

# Create your views here.

def generate_text(request):
    if request.method == "POST":
        client = OpenAI(api_key=settings.OPENAI_KEY)

        # Get prompt from user via GET or POST
        prompt = request.POST.get("prompt")

        try:
            response = client.responses.create(
                model="gpt-4o-mini",  # You can switch to gpt-4o, gpt-4, etc.
                input=prompt,
                store=True
            )

            text = response.output_text

        except Exception as e:
            text = f"Error: {str(e)}"
        print(text)
        return render(request, "generate_text.html", {
            "data": text,
            "prompt": prompt
        })
    return render(request, "generate_text.html")

def generate_image(request):
    if request.method == "POST":
        prompt = request.POST.get("prompt")
        image_size = request.POST.get("size")
        client = OpenAI(api_key=settings.OPENAI_KEY)

        # Generate an image
        response = client.images.generate(
            model="gpt-image-1",  # OpenAI's image generation model
            prompt= prompt,
            size= image_size # Can also be "256x256" or "1024x1024"
        )

        # Extract the image URL
        image_url = response.data[0].url

        return render(request, "home.html", {
            "image_url": image_url
        })
    return render(request, "generate_image.html")

def rag_chat(request):
    if request.method == "POST":
        query = request.POST.get("q", "")
        if not query:
            return JsonResponse({"error": "Query missing"}, status=400)

        answer = get_rag_answer(query)
        return render(request,"rag.html",{"query": query, "answer": answer})
    return render(request,"rag.html")