import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../features/Auth/store/auth.store'
import AppLayout from '../shared/layouts/AppLayout.vue'

const router = createRouter({
    history: createWebHistory(import.meta.env.BASE_URL),
    routes: [
        {
            path: '/login',
            name: 'login',
            component: () => import('../features/Auth/views/LoginView.vue')
        },
        {
            path: '/',
            component: AppLayout,
            meta: { requiresAuth: true }, // Rutas Protegidas
            children: [
                {
                    path: 'home',
                    name: 'home',
                    component: () => import('../features/Home/views/HomeView.vue')
                },
                {
                    path: 'clients',
                    name: 'clients',
                    component: () => import('../features/Clients/views/ClientsView.vue')
                },
                {
                    path: 'memberships',
                    name: 'memberships',
                    component: () => import('../features/Memberships/views/MembershipsView.vue')
                },
                {
                    path: 'pos',
                    name: 'pos',
                    component: () => import('../features/POS/views/POSView.vue')
                },
                {
                    path: 'users',
                    name: 'users',
                    meta: { requiresAdmin: true },
                    component: () => import('../features/Users/views/UsersView.vue')
                },
                {
                    path: '',
                    redirect: '/home'
                }
            ]
        },
        {
            path: '/:pathMatch(.*)*',
            redirect: '/login'
        }
    ]
})

// Navigation Guard Global
router.beforeEach((to, _from, next) => {
    const store = useAuthStore()

    if (to.meta.requiresAuth && !store.isAuthenticated) {
        next('/login')
    } else if (to.name === 'login' && store.isAuthenticated) {
        next('/home')
    } else if (to.meta.requiresAdmin && store.user?.role !== 'admin') {
        next('/home') // Redirigir si no es admin
    } else {
        next()
    }
})

export default router
