from PIL import Image
import io
from django.test import TestCase
from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile
from kcd2.models import Images, Categories

class ViewsTest(TestCase):
    def setUp(self):
        self.category = Categories.objects.create(name="TestCat")
        self.image = Images.objects.create(
            name="ExistingImage",
            path=SimpleUploadedFile("test.jpg", b"content"),
            category=self.category
        )

    def create_image(self, name="test.jpg"):
        """Создаёт валидный JPEG-файл в памяти."""
        image = Image.new('RGB', (100, 100), color='red')
        image_file = io.BytesIO()
        image.save(image_file, 'JPEG')
        image_file.seek(0)
        return SimpleUploadedFile(name, image_file.read(), content_type="image/jpeg")

    def test_index_view(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "ExistingImage")

    def test_show_post_view(self):
        response = self.client.get(reverse('post', args=[self.image.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "ExistingImage")

    def test_show_post_404(self):
        response = self.client.get(reverse('post', args=[999]))
        self.assertEqual(response.status_code, 404)

    def test_add_image_view_get(self):
        response = self.client.get(reverse('add_image'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Добавить изображение")

    def test_add_image_view_post(self):
        img = self.create_image("new.jpg")
        response = self.client.post(reverse('add_image'), {
            'name': 'NewImage',
            'category': self.category.pk,
            'path': img
        })
        self.assertRedirects(response, reverse('home'))
        self.assertTrue(Images.objects.filter(name='NewImage').exists())

    def test_delete_image_view_get(self):
        response = self.client.get(reverse('delete_image'))
        self.assertEqual(response.status_code, 200)

    def test_delete_image_view_post(self):
        self.assertTrue(Images.objects.filter(name="ExistingImage").exists())
        response = self.client.post(reverse('delete_image'), {'name': 'ExistingImage'})
        self.assertRedirects(response, reverse('home'))
        self.assertFalse(Images.objects.filter(name="ExistingImage").exists())

    def test_delete_image_not_found(self):
        response = self.client.post(reverse('delete_image'), {'name': 'NonExistent'})
        self.assertEqual(response.status_code, 404)

    def test_show_category(self):
        response = self.client.get(reverse('category', args=[self.category.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "ExistingImage")