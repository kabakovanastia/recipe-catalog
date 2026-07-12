<script setup>
import { ref, onMounted } from 'vue';
import { useRoute } from 'vue-router';
import api from '../api';
import { useAuthStore } from '../stores/auth';

const route = useRoute();
const auth = useAuthStore();
const recipe = ref(null);
const commentText = ref('');

async function loadRecipe() {
  const res = await api.get(`/api/recipes/${route.params.id}`);
  recipe.value = res.data;
}

async function addComment() {
  if (!commentText.value.trim()) return;
  await api.post(`/api/comments/${recipe.value.id}`, { text: commentText.value });
  commentText.value = '';
  await loadRecipe();
}

async function deleteComment(id) {
  await api.delete(`/api/comments/${id}`);
  await loadRecipe();
}

onMounted(loadRecipe);
</script>

<template>
  <div v-if="recipe" class="recipe-detail">
    <h1>{{ recipe.title }}</h1>
    <span class="badge">{{ recipe.category.name }}</span>
    <img :src="recipe.image_url || 'https://via.placeholder.com/600x300'" class="main-img" />
    <p class="desc">{{ recipe.description }}</p>
    
    <h2>Ингредиенты</h2>
    <pre class="block">{{ recipe.ingredients }}</pre>

    <h2>Шаги приготовления</h2>
    <pre class="block">{{ recipe.steps }}</pre>

    <hr />
    <h2>Комментарии</h2>
    <div v-if="auth.isAuthenticated" class="comment-form">
      <textarea v-model="commentText" placeholder="Напишите комментарий..."></textarea>
      <button @click="addComment">Отправить</button>
    </div>
    <p v-else>Войдите, чтобы оставлять комментарии.</p>

    <div class="comments">
      <div v-for="c in recipe.comments" :key="c.id" class="comment">
        <strong>{{ c.author.username }}</strong> <em>({{ new Date(c.created_at).toLocaleDateString() }})</em>
        <p>{{ c.text }}</p>
        <button v-if="auth.isAdmin || auth.user?.id === c.author.id" @click="deleteComment(c.id)" class="del-btn">Удалить</button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.recipe-detail { max-width: 800px; margin: 0 auto; padding: 20px; font-family: sans-serif; }
.main-img { width: 100%; max-height: 400px; object-fit: cover; border-radius: 8px; margin: 15px 0; }
.block { background: #f9f9f9; padding: 15px; border-left: 4px solid #42b883; white-space: pre-wrap; font-family: inherit; }
.comment { border-bottom: 1px solid #eee; padding: 10px 0; }
.comment-form textarea { width: 100%; height: 80px; margin-bottom: 10px; }
.del-btn { background: #ff4d4f; color: white; border: none; padding: 4px 8px; cursor: pointer; border-radius: 4px; }
</style>