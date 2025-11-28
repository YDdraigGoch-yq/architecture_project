import smtplib
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Building, Architect
from .forms import BuildingForm, ContactForm
from email.mime.text import MIMEText
from email.utils import formataddr


def index(request):
    # ホームページに（最大20個）最新投稿の建築を表示する
    buildings = Building.objects.all().order_by('-id')[:20]
    return render(request, 'index.html', {'buildings': buildings})

def buildings_list(request):
    return render(request, 'buildings_list.html', {
        'buildings': Building.objects.all()
    })

def architects_list(request):
    return render(request, 'architects_list.html', {
        'architects': Architect.objects.all()
    })

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # フォームデータ取得
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            phone = form.cleaned_data.get('phone', '未入力')
            message = form.cleaned_data['message']

            # メール送信
            try:
                sender_email = "your-email@gmail.com"
                sender_password = "your-app-password"
                recipient_email = "dorothydolores55@gmail.com"

                msg = MIMEText(f"""
                               お名前: {name}
                               メールアドレス: {email}
                               電話番号: {phone}
                               お問い合わせ内容:{message}
                                """)
                msg['Subject'] = f'【お問い合わせ】{name} 様から'
                msg['From'] = formataddr(('送信者名', sender_email))
                msg['To'] = recipient_email

                with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
                    server.login(sender_email, sender_password)
                    server.send_message(msg)

                messages.success(request, 'お問い合わせいただきありがとうございました。返信をお待ちください。')
                return redirect('contact')

            except Exception as e:
                messages.error(request, 'メール送信中にエラーが発生しました。もう一度お試しください。')
                print(e)

    else:
        form = ContactForm()

    return render(request, 'contact.html', {'form': form})

def upload_building(request):
    if request.method == 'POST':
        form = BuildingForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = BuildingForm()
    return render(request, 'upload.html', {'form': form})