<script setup>
import { ref } from 'vue';
import { useAuthStore } from './stores/auth';

const auth = useAuthStore();
const showAuthModal = ref(false);
const isRegistering = ref(false);
const username = ref('');
const email = ref('');
const password = ref('');
const errorMsg = ref('');

async function handleAuth() {
  errorMsg.value = '';
  try {
    if (isRegistering.value) {
      await auth.register(username.value, email.value, password.value);
    } else {
      await auth.login(username.value, password.value);
    }
    showAuthModal.value = false;
    username.value = '';
    email.value = '';
    password.value = '';
  } catch (e) {
    errorMsg.value = e.response?.data?.detail || 'Ошибка авторизации. Проверьте данные.';
  }
}
</script>

<template>
  <div>
    <header class="navbar">
      <div class="nav-container">
        <router-link to="/" class="logo">🍳 Каталог рецептов</router-link>
        <nav>
          <router-link to="/">Главная</router-link>
          <router-link v-if="auth.isAdmin" to="/admin">Админ-панель</router-link>
          <span v-if="auth.isAuthenticated" class="user-info">
            Привет, <strong>{{ auth.user?.username }}</strong>
            <button @click="auth.logout" class="btn-logout">Выйти</button>
          </span>
          <button v-else @click="showAuthModal = true" class="btn-login">Войти / Регистрация</button>
        </nav>
      </div>
    </header>

    <main>
      <router-view></router-view>
    </main>

    <!-- Модальное окно входа / регистрации -->
    <div v-if="showAuthModal" class="modal-overlay" @click.self="showAuthModal = false">
      <div class="modal">
        <h2>{{ isRegistering ? 'Регистрация' : 'Вход в систему' }}</h2>
        <p v-if="errorMsg" class="error">{{ errorMsg }}</p>
        <form @submit.prevent="handleAuth">
          <input v-model="username" placeholder="Логин" required />
          <input v-if="isRegistering" v-model="email" type="email" placeholder="Email" required />
          <input v-model="password" type="password" placeholder="Пароль" required />
          <button type="submit">{{ isRegistering ? 'Зарегистрироваться' : 'Войти' }}</button>
        </form>
        <p class="switch-mode" @click="isRegistering = !isRegistering; errorMsg = ''">
          {{ isRegistering ? 'Уже есть аккаунт? Войти' : 'Нет аккаунта? Зарегистрироваться' }}
        </p>
        <button class="close-btn" @click="showAuthModal = false">✕</button>
      </div>
    </div>
  </div>
</template>

<style>
body {
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  background-color: #f5f5f5;
  color: #333;
}
.navbar {
  background-color: #fff;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
  padding: 15px 0;
  margin-bottom: 20px;
}
.nav-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.logo {
  font-size: 20px;
  font-weight: bold;
  text-decoration: none;
  color: #42b883;
}
nav {
  display: flex;
  align-items: center;
  gap: 20px;
}
nav a {
  text-decoration: none;
  color: #555;
  font-weight: 500;
}
nav a.router-link-active {
  color: #42b883;
}
.btn-login, .btn-logout {
  background: #42b883;
  color: white;
  border: none;
  padding: 8px 16px;
  border-radius: 4px;
  cursor: pointer;
  font-weight: 500;
}
.btn-logout {
  background: #ff4d4f;
}
.user-info {
  display: flex;
  align-items: center;
  gap: 10px;
}
.modal-overlay {
  position: fixed;
  top: 0; left: 0; right: 0; bottom: 0;
  background: rgba(0,0,0,0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
}
.modal {
  background: white;
  padding: 30px;
  border-radius: 8px;
  width: 100%;
  max-width: 350px;
  position: relative;
  box-shadow: 0 4px 12px rgba(0,0,0,0.15);
}
.modal form {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-top: 15px;
}
.modal input {
  padding: 10px;
  border: 1px solid #ccc;
  border-radius: 4px;
  font-size: 14px;
}
.modal button[type="submit"] {
  background: #42b883;
  color: white;
  border: none;
  padding: 10px;
  border-radius: 4px;
  cursor: pointer;
  font-size: 16px;
  font-weight: bold;
}
.switch-mode {
  margin-top: 15px;
  text-align: center;
  color: #42b883;
  cursor: pointer;
  font-size: 14px;
}
.close-btn {
  position: absolute;
  top: 10px; right: 15px;
  background: none; border: none;
  font-size: 18px; cursor: pointer; color: #888;
}
.error {
  color: #ff4d4f;
  font-size: 14px;
  margin: 10px 0 0 0;
}
</style>