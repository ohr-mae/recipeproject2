from django.shortcuts import render, get_object_or_404, redirect
from django.core.mail import send_mail
from django.conf import settings

from .models import Recipe
from .forms import RecipeForm, CommentForm, ContactForm


def recipe_edit(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    if request.method == "POST":
        form = RecipeForm(request.POST, request.FILES, instance=recipe)
        if form.is_valid():
            form.save()
            return redirect('recipe_detail', pk=recipe.pk)
    else:
        form = RecipeForm(instance=recipe)
    return render(request, 'recipe_edit.html', {'form': form, 'recipe': recipe})

def recipe_list(request):
    # 検索ワードを取得
    query = request.GET.get('q')

    if query:
        # タイトル・材料・カテゴリーを部分一致で検索
        recipes = Recipe.objects.filter(
            title__icontains=query
        ) | Recipe.objects.filter(
            ingredients__icontains=query
        ) | Recipe.objects.filter(
            category__icontains=query
        )

        recipes = recipes.order_by('-created_at')
    else:
        # 検索なし → 全件表示
        recipes = Recipe.objects.all().order_by('-created_at')

    return render(request, 'index.html', {
        'recipes': recipes,
        'query': query,
    })



def recipe_detail(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    comment_form = CommentForm()

    return render(request, 'detail.html', {
        'recipe': recipe,
        'comment_form': comment_form,
    })


def recipe_create(request):
    if request.method == "POST":
        form = RecipeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('recipe_list')
    else:
        form = RecipeForm()

    return render(request, 'create_recipe.html', {'form': form})

def recipe_delete(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    if request.method == "POST":
        recipe.delete()
        return redirect('recipe_list')  # 一覧ページへリダイレクト
    return render(request, 'recipe_confirm_delete.html', {'recipe': recipe})


def add_comment(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.recipe = recipe
            comment.save()
    return redirect('recipe_detail', pk=pk)


def contact(request):
    message_sent = False

    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data["name"]
            email = form.cleaned_data["email"]
            message = form.cleaned_data["message"]

            send_mail(
                subject=f"お問い合わせ from {name}",
                message=message,
                from_email=email,
                recipient_list=[settings.EMAIL_HOST_USER],
            )
            message_sent = True
    else:
        form = ContactForm()

    return render(request, "contact.html", {
        "form": form,
        "message_sent": message_sent
    })
