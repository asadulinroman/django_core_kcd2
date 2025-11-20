from unittest.mock import patch
from django.test import TestCase
from django.core.files.uploadedfile import SimpleUploadedFile
from kcd2.models import Images, Categories

class CategoriesModelTest(TestCase):
    def test_category_str(self):
        cat = Categories.objects.create(name="Nature")
        self.assertEqual(str(cat), "Nature")

class ImagesModelTest(TestCase):
    def setUp(self):
        self.category = Categories.objects.create(name="TestCat")
        self.image_file = SimpleUploadedFile("test.jpg", b"file_content", content_type="image/jpeg")

    def test_image_creation(self):
        image = Images.objects.create(
            name="Test Image",
            path=self.image_file,
            category=self.category
        )
        self.assertEqual(image.size, len(b"file_content"))
        self.assertEqual(str(image), "Test Image")

    def test_unique_name(self):
        Images.objects.create(name="Unique", path=self.image_file, category=self.category)
        with self.assertRaises(Exception):  # IntegrityError
            Images.objects.create(name="Unique", path=self.image_file, category=self.category)

    @patch("os.path.exists", return_value=True)
    @patch("os.remove")
    def test_delete_removes_file(self, mock_remove, mock_exists):
        image = Images.objects.create(name="ToDelete", path=self.image_file, category=self.category)
        file_path = image.path.path
        image.delete()
        mock_remove.assert_called_once_with(file_path)
