from PIL import Image
import io
from django.test import TestCase
from kcd2.forms import AddImageForm, DeleteImageForm
from kcd2.models import Categories
from django.core.files.uploadedfile import SimpleUploadedFile

def create_valid_image(name="test.jpg"):
    """Создаёт валидный JPEG в памяти."""
    image = Image.new('RGB', (100, 100), color='blue')
    image_file = io.BytesIO()
    image.save(image_file, 'JPEG')
    image_file.seek(0)
    return SimpleUploadedFile(name, image_file.read(), content_type="image/jpeg")

class AddImageFormTest(TestCase):
    def setUp(self):
        self.category = Categories.objects.create(name="TestCat")
        self.valid_data = {'name': 'TestImg', 'category': self.category.pk}
        self.valid_files = {'path': create_valid_image("test.jpg")}  # ← валидное изображение

    def test_form_valid(self):
        form = AddImageForm(data=self.valid_data, files=self.valid_files)
        self.assertTrue(form.is_valid())

    def test_form_missing_category(self):
        data = self.valid_data.copy()
        data['category'] = ''
        form = AddImageForm(data=data, files=self.valid_files)
        self.assertFalse(form.is_valid())

class DeleteImageFormTest(TestCase):
    def test_valid_name(self):
        form = DeleteImageForm(data={'name': 'MyImage'})
        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data['name'], 'MyImage')

    def test_name_too_long(self):
        long_name = 'x' * 256
        form = DeleteImageForm(data={'name': long_name})
        self.assertFalse(form.is_valid())
