from django import forms
from .models import Recipe, Comment


# -------------------------
#  レシピ投稿フォーム
# -------------------------
class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = ['title', 'image', 'category', 'ingredients', 'instructions']

        # ラベルを日本語化
        labels = {
            'title': 'タイトル',
            'image': '画像',
            'category': 'カテゴリー',
            'ingredients': '材料',
            'instructions': '作り方',
        }

        # Bootstrap デザイン適用
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'category': forms.TextInput(attrs={'class': 'form-control'}),
            'ingredients': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'instructions': forms.Textarea(attrs={'class': 'form-control', 'rows': 6}),
        }


# -------------------------
#  コメントフォーム
# -------------------------
class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['name', 'text']

        labels = {
            'name': 'お名前',
            'text': 'コメント内容',
        }

        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'text': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


# -------------------------
#  お問い合わせフォーム
# -------------------------
class ContactForm(forms.Form):
    name = forms.CharField(
        max_length=50,
        label="お名前",
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    email = forms.EmailField(
        label="メールアドレス",
        widget=forms.EmailInput(attrs={'class': 'form-control'})
    )
    message = forms.CharField(
        label="メッセージ",
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5})
    )

