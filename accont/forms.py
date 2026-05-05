from django import forms
from accont.models import CustomUser
from ahang.models import Ahang , Author , Category


class LoginForm(forms.Form):
    username = forms.CharField(max_length=20,label='نام کاربری', widget=forms.TextInput(attrs={'class':'form-control'}))
    password = forms.CharField(max_length=20, label='گذرواژه', widget=forms.PasswordInput(attrs={'class':'form-control'}))




class RegisterForm(forms.ModelForm):

    password1 = forms.CharField(
        label='رمز عبور',
        widget=forms.PasswordInput(attrs={'class': 'form-control'})
    )
    password2 = forms.CharField(
        label='تکرار رمز عبور',
        widget=forms.PasswordInput(attrs={'class': 'form-control'})
    )
    
    class Meta:
        model = CustomUser
        fields = ['username', 'first_name', 'last_name', 'email', 
                 'phon_number', 'address', 'profil_pic', 'bio', 'birthdate']

        
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'birthdate': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
            'profil_pic': forms.FileInput(attrs={'class': 'form-control'}),
        }
    
    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get('password1')
        password2 = cleaned_data.get('password2')
        
        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("رمز عبور و تکرار آن مطابقت ندارند")
        
        return cleaned_data
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        user.is_active = True
        if commit:
            user.save()
        return user



class MosicForm (forms.ModelForm):
    class Maeta :
        model = Ahang
        fields = ['title','author','category','mosic','matn','cover']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'عنوان آهنگ'}),
            'author': forms.Select(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'mosic': forms.FileInput(attrs={'class': 'form-control'}),
            'matn': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'متن آهنگ'}),
            'cover': forms.FileInput(attrs={'class': 'form-control'}),
        }       
        labels = {
            'title': 'عنوان آهنگ',
            'author': 'خواننده',
            'category': 'دسته‌بندی',
            'mosic': 'فایل صوتی',
            'matn': 'متن آهنگ',
            'cover': 'جلد آهنگ',
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['author'].empty_label = '--- انتخاب خواننده ---'
        self.fields['category'].empty_label = '--- انتخاب دسته‌بندی ---'
        

        self.fields['author'].queryset = Author.objects.all().order_by('name')
        self.fields['category'].queryset = Category.objects.all().order_by('name')

        self.fields['author'].widget.attrs.update({'class': 'form-control select2'})
        self.fields['category'].widget.attrs.update({'class': 'form-control select2'})



class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ['name', 'ask']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control', 
                'placeholder': 'نام خواننده را وارد کنید'
            }),
            'ask': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            }),
        }
        labels = {
            'name': 'نام خواننده',
            'ask': 'عکس پروفایل',
        }

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'نام دسته‌بندی را وارد کنید'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'توضیحات دسته‌بندی را وارد کنید',
                'rows': 4
            }),
        }
        labels = {
            'name': 'نام دسته‌بندی',
            'description': 'توضیحات',
        }





