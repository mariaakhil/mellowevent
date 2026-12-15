from django.contrib import messages
from django.shortcuts import redirect, render

from ..forms import EnquiryForm, event_type_options
from ..models import ContactSection


def contact(request):
    text = ContactSection.objects.first()
    selected = request.GET.get("service", "")
    if request.method == "POST":
        data = request.POST.copy()
        data["event_date"] = data.pop("date", [""])[0]
        form = EnquiryForm(data)
        if form.is_valid():
            form.save()
            messages.success(request, text.success_message if text else "Thank you! We will be in touch shortly.")
            return redirect("contact")
        messages.error(request, "Please check your details and try again.")
        selected = request.POST.get("service", "")
    return render(request, "contact.html", {
        "page": "contact",
        "contact": text,
        "services": event_type_options(),
        "selected_service": selected,
    })
