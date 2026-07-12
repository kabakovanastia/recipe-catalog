<script setup>
import { ref, onMounted, watch } from 'vue';
import api from '../api';

const recipes = ref([]);
const categories = ref([]);
const selectedCategory = ref('');
const searchQuery = ref('');

async function fetchRecipes() {
  const params = {};
  if (selectedCategory.value) params.category_id = selectedCategory.value;
  if (searchQuery.value) params.search = searchQuery.value;
  const res = await api.get('/api/recipes', { params });
  recipes.value = res.data;
}

onMounted(async () => {
  const catsRes = await api.get('/api/categories');
  categories.value = catsRes.data;
  fetchRecipes();
});

watch([selectedCategory, searchQuery], () => fetchRecipes());
</script>

<template>
  <div class="container">
    <h1>Каталог рецептов</h1>
    <div class="filters">
      <input v-model="searchQuery" placeholder="Поиск блюда..." />
      <select v-model="selectedCategory">
        <option value="">Все категории</option>
        <option v-for="cat in categories" :key="cat.id" :value="cat.id">{{ cat.name }}</option>
      </select>
    </div>
    <div class="grid">
      <div v-for="recipe in recipes" :key="recipe.id" class="card">
        <img :src="recipe.image_url || 'https://via.placeholder.com/300x200'" alt="Блюдо" />
        <h3>{{ recipe.title }}</h3>
        <span class="badge">{{ recipe.category.name }}</span>
        <p>{{ recipe.description }}</p>
        <router-link :to="`/recipe/${recipe.id}`">Открытый рецепт</router-link>
      </div>
    </div>
  </div>
</template>

<style scoped>
.container { max-width: 1200px; margin: 0 auto; padding: 20px; font-family: sans-serif; }
.filters { display: flex; gap: 10px; margin-bottom: 20px; }
.filters input, .filters select { padding: 8px; font-size: 16px; border: 1px solid #ccc; border-radius: 4px; }
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 20px; }
.card { border: 1px solid #ddd; border-radius: 8px; padding: 15px; background: #fff; }
.card img { width: 100%; height: 180px; object-fit: cover; border-radius: 4px; }
.badge { background: #eee; padding: 4px 8px; border-radius: 4px; font-size: 12px; font-weight: bold; }
</style>