from django import forms
from kcd2.models import Categories, Images

class AddImageForm(forms.ModelForm):

    category = forms.ModelChoiceField(queryset=Categories.objects.all(), label='Категория',
                                      empty_label='Категория не выбрана')

    class Meta:
        model = Images
        fields = ['name','path','category']
        error_messages = {
            'name': {
                'max_length': "Название изображения не должно превышать 255 символов и не должно быть пустым.",
                'unique': "Изображение с таким именем уже существует.",
            }
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['path'].error_messages['invalid_image'] = (
            "Пожалуйста, загрузите файл изображения (например, .jpg, .png)."
        )

class DeleteImageForm(forms.Form):

    name = forms.CharField(label='Название', max_length=255)