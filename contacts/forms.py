from django import forms 

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100, label="Adiniz")
    email = forms.EmailField(label="E-poct unvaniniz")
    message = forms.CharField(widget=forms.Textarea,  label="Mesajiniz")


    