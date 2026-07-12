import { createRouter, createWebHistory } from 'vue-router';
import HomeView from '../views/HomeView.vue';
import RecipeView from '../views/RecipeView.vue';
import AdminView from '../views/AdminView.vue';
import { useAuthStore } from '../stores/auth';

const routes = [
  { path: '/', component: HomeView },
  { path: '/recipe/:id', component: RecipeView },
  { 
    path: '/admin', 
    component: AdminView,
    beforeEnter: (to, from, next) => {
      const auth = useAuthStore();
      if (auth.isAdmin) next();
      else next('/');
    }
  }
];

export default createRouter({
  history: createWebHistory(),
  routes
});