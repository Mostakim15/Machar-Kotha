from django.core.mail import EmailMessage,send_mail
import os

class Util:
    @staticmethod
    def send_email(data):
        try:
            email = EmailMessage(
                subject=data['email_subject'], 
                body=data['email_body'], 
                from_email=os.getenv('EMAIL_FROM'),
                to=[data['to_email']]
            
            )
            print('Sending email to:', data['to_email'])
            #email.send()
            result = email.send(fail_silently=False)
            print('Email sent successfully.', 'Result:', result)
            return result
        except Exception as e:
            print('Error sending email:', str(e))