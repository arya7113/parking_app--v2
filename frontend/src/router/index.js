import { createRouter, createWebHistory } from 'vue-router';
import HomePage from '@/components/main/HomePage.vue';
import Login from '@/components/auth/Login.vue';
import Register from '@/components/auth/Register.vue';
import Dashboard from '@/components/admin/Dashboard.vue';

const routes = [
    {path: '/', name: 'home', component: HomePage},
    {path: '/login', name: 'login', component: Login},
    {path: '/register', name: 'register', component: Register},
    {path: '/admin/dashboard', name: 'admin-dashboard', component:Dashboard}
];


const router = createRouter({
    history: createWebHistory(),
    routes
});

export default router;  