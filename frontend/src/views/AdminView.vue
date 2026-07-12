<script setup>
import { ref, onMounted, reactive } from 'vue';
import api from '../api';

const categories = ref([]);
const recipes = ref([]);
const newCategory = ref('');

const form = reactive({
  title: '', description: '', ingredients: '', steps: '', category_id: '', image_url: ''
});

async function fetchData() {
  const [cats, recs] = await Promise.all([api.get('/api/categories'), api.get('/api/recipes')]);
  categories.value = cats.data;
  recipes.value = recs.data;
}

async function addCategory() {
  if (!newCategory.value) return;
  await api.post('/api/categories', { name: newCategory.value });
  newCategory.value = '';
  fetchData();
}

async function deleteCategory(id) {
  await api.delete(`/api/categories/${id}`);
  fetchData();
}

async function createRecipe() {
  await api.post('/api/recipes', form);
  Object.keys(form).forEach(k => form[k] = '');
  fetchData();
}

async function deleteRecipe(id) {
  await api.delete(`/api/recipes/${id}`);
  fetchData();
}

onMounted(fetchData);
</script>

<template>
  <div class="admin">
    <h1>Панель администратора</h1>
    
    <section>
      <h2>Управление категориями</h2>
      <div class="row">
        <input v-model="newCategory" placeholder="Новая категория" />
        <button @click="addCategory">Добавить</button>
      </div>
      <ul>
        <li v-for="cat in categories" :key="cat.id">
          {{ cat.name }} <button @click="deleteCategory(cat.id)" class="del-btn">х</button>
        </li>
      </ul>
    </section>

    <section>
      <h2>Добавить рецепт</h2>
      <form @submit.prevent="createRecipe" class="recipe-form">
        <input v-model="form.title" placeholder="Название блюда" required />
        <select v-model="form.category_id" required>
          <option value="" disabled>Выберите категорию</option>
          <option v-for="c in categories" :key="c.id" :value="c.id">{{ c.name }}</option>
        </select>
        <input v-model="form.image_url" placeholder="URL изображения" />
        <textarea v-model="form.description" placeholder="Краткое описание" required></textarea>
        <textarea v-model="form.ingredients" placeholder="Ингредиенты (с новой строки)" required></textarea>
        <textarea v-model="form.steps" placeholder="Шаги приготовления" required></textarea>
        <button type="submit">Создать рецепт</button>
      </form>
    </section>

    <section>
      <h2>Список рецептов</h2>
      <ul>
        <li v-for="r in recipes" :key="r.id">
          {{ r.title }} ({{ r.category.name }}) <button @click="deleteRecipe(r.id)" class="del-btn">Удалить</button>
        </li>
      </ul>
    </section>
  </div>
</template>

<style scoped>
.admin { max-width: 900px; margin: 0 auto; padding: 20px; font-family: sans-serif; }
section { margin-bottom: 40px; background: #fff; padding: 20px; border: 1px solid #ddd; border-radius: 8px; }
.row { display: flex; gap: 10px; margin-bottom: 15px; }
.recipe-form { display: flex; flex-direction: column; gap: 10px; }
.recipe-form input, .recipe-form select, .recipe-form textarea { padding: 8px; border: 1px solid #ccc; border-radius: 4px; }
.recipe-form textarea { height: 80px; }
.del-btn { color: red; cursor: pointer; border: none; background: none; font-weight: bold; }
</style>