from django.shortcuts import get_object_or_404
from django.http import HttpResponse
from django.template.loader import render_to_string
from weasyprint import HTML, CSS
from .models import Invoice


def invoice_pdf_view(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)
    html_string = render_to_string("billing/invoice_detail.html", {"invoice": invoice})
    html = HTML(string=html_string, base_url=request.build_absolute_uri())
    pdf_bytes = html.write_pdf()

    response = HttpResponse(pdf_bytes, content_type="application/pdf")
    response["Content-Disposition"] = f"inline; filename=invoice_{invoice.number}.pdf"
    return response
