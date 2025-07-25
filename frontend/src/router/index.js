import { createRouter, createWebHistory } from 'vue-router';
import HomePage from '@/components/main/HomePage.vue';
import Login from '@/components/auth/Login.vue';
import Register from '@/components/auth/Register.vue';
import Dashboard from '@/components/admin/Dashboard.vue';
import CreateLot from '@/components/admin/CreateLot.vue';
import EditLot from '@/components/admin/EditLot.vue';
import ViewLot from '@/components/admin/ViewLot.vue';  
import ViewSpot from '@/components/admin/ViewSpot.vue';
import UserView from '@/components/admin/UserView.vue';


const routes = [
    {path: '/', name: 'home', component: HomePage},
    {path: '/login', name: 'login', component: Login},
    {path: '/register', name: 'register', component: Register},
    {path: '/admin/dashboard', name: 'admin-dashboard', component:Dashboard},
    {path: '/admin/create_lot', name: 'create-lot', component: CreateLot },
    {path: '/admin/edit_lot/:id',name: 'edit-lot', component: EditLot },
    {path: '/admin/view_spot/:id',name: 'view-spot', component: ViewSpot },
    {path: '/admin/view_lot/:id',name: 'view-lot', component: ViewLot },
    {path: '/admin/user_view',name: 'user-view', component: UserView },
];


const router = createRouter({
    history: createWebHistory(),
    routes
});

export default router;  