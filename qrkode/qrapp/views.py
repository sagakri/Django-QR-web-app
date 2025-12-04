import os
import qrcode
from django.conf import settings
from django.shortcuts import render, redirect
from django.views import View
from .forms import QRForm
from .models import QRHistory


class QRGenerateView(View):
    template_name = 'qrapp/qr_form.html'

    def get(self, request):
        form = QRForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = QRForm(request.POST)
        if form.is_valid():
            text = form.cleaned_data['text']
            fg = form.cleaned_data['fg_color']
            bg = form.cleaned_data['bg_color']
            box_size = form.cleaned_data['box_size']

            # создаём объект QR-кода
            qr = qrcode.QRCode(
                version=1,
                box_size=box_size,
                border=4,
            )
            qr.add_data(text)
            qr.make(fit=True)

            img = qr.make_image(fill_color=fg, back_color=bg)

            # путь к папке history внутри MEDIA_ROOT
            history_dir = os.path.join(settings.MEDIA_ROOT, 'history')
            os.makedirs(history_dir, exist_ok=True)

            filename = f"qr_{len(os.listdir(history_dir)) + 1}.png"
            full_path = os.path.join(history_dir, filename)

            img.save(full_path)

            # создаём запись в БД
            rel_path = os.path.join('history', filename)
            record = QRHistory.objects.create(
                text=text,
                fg_color=fg,
                bg_color=bg,
                image=rel_path
            )

            return redirect('qrapp:qr-detail', pk=record.pk)

        return render(request, self.template_name, {'form': form})


class QRDetailView(View):
    template_name = 'qrapp/qr_detail.html'

    def get(self, request, pk):
        qr = QRHistory.objects.get(pk=pk)
        return render(request, self.template_name, {'qr': qr})


class QRHistoryListView(View):
    template_name = 'qrapp/qr_history.html'

    def get(self, request):
        history = QRHistory.objects.all()
        return render(request, self.template_name, {'history': history})
