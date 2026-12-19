import json
from django.shortcuts import render,redirect,get_object_or_404
from django.views.decorators.http import require_POST
from .models import Recipe
from .recipe_format import validate,encode,decode

def language(r):
    if r.GET.get('lang') in ('kk','ru'): r.session['lang']=r.GET['lang']
    return r.session.get('lang','kk')
def provider(ingredients,lang):
    ru=lang=='ru'
    return json.dumps({'title':'Овощной салат (демо)' if ru else 'Көкөніс салаты (демо)','ingredients':['Огурец','Помидор','Зелень'] if ru else ['Қияр','Қызанақ','Көк шөп'],'steps':['Вымойте овощи.','Нарежьте овощи.','Смешайте ингредиенты.','Подавайте салат.'] if ru else ['Көкөністерді жуыңыз.','Көкөністерді тураңыз.','Өнімдерді араластырыңыз.','Салатты ұсыныңыз.']},ensure_ascii=False)
def index(r):
    lang=language(r); error=False
    if r.method=='POST':
        r.session.pop('draft',None)
        try:
            ingredients=r.POST.get('ingredients','').strip(); minutes=int(r.POST.get('minutes',30))
            if not ingredients or len(ingredients)>1000 or minutes not in (15,30,60): raise ValueError()
            d=validate(provider(ingredients,lang)); r.session['draft']={'ingredients':ingredients,'minutes':minutes,'recipe':encode(d)}
        except Exception: error=True
    draft=r.session.get('draft') or {}
    return render(r,'recipes/index.html',{'lang':lang,'draft':draft,'data':decode(draft.get('recipe')),'error':error})
@require_POST
def save(r):
    d=r.session.get('draft')
    if isinstance(d,dict) and isinstance(d.get('recipe'),str) and d['recipe'].strip():
        Recipe.objects.create(ingredients=d.get('ingredients',''),minutes=d.get('minutes',30),recipe=d['recipe']); r.session.pop('draft',None)
    return redirect('saved')
def saved(r):
    q=r.GET.get('q',''); items=Recipe.objects.filter(ingredients__icontains=q).order_by('-id')
    return render(r,'recipes/saved.html',{'lang':language(r),'items':[(i,decode(i.recipe)) for i in items],'q':q})
def cooking(r,pk=None):
    lang=language(r); raw=get_object_or_404(Recipe,pk=pk).recipe if pk is not None else (r.session.get('draft') or {}).get('recipe'); d=decode(raw)
    return render(r,'recipes/cooking.html',{'lang':lang,'data':d,'pk':pk})
