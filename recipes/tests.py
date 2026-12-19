import json
from django.test import TestCase
from .recipe_format import validate,encode,decode
from .models import Recipe
from unittest.mock import patch
class Tests(TestCase):
    def test_roundtrip(self):
        d={'title':'Test','ingredients':['a'],'steps':['b']}; self.assertEqual(decode(encode(d)),d)
    def test_invalid(self):
        for raw in ['', '{}','{"title":"a","title":"b","ingredients":["a"],"steps":["b"]}',json.dumps({'title':'a','ingredients':['b'],'steps':[]})]:
            with self.assertRaises(ValueError): validate(raw)
    def test_save(self):
        self.client.post('/',{'ingredients':'tomato','minutes':30}); self.assertEqual(self.client.get('/cook/').status_code,200); self.client.post('/save/'); self.assertEqual(Recipe.objects.count(),1); self.assertContains(self.client.get('/saved/'),'Дайындау')
    def test_provider_failure(self):
        with patch('recipes.views.provider',return_value='{}'): self.client.post('/',{'ingredients':'a','minutes':30})
        self.client.post('/save/'); self.assertEqual(Recipe.objects.count(),0)
    def test_legacy(self):
        item=Recipe.objects.create(ingredients='old',recipe='<script>old</script>'); self.assertContains(self.client.get('/saved/'),'&lt;script&gt;'); self.assertContains(self.client.get(f'/cook/{item.pk}/'),'Тексерілген қадамдар жоқ')
