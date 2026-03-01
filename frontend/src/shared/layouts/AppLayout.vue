<template>
  <div class="h-screen flex bg-background text-white overflow-hidden">
    <!-- Sidebar -->
    <aside class="w-64 bg-surface border-r border-gray-700 hidden md:flex flex-col">
      <div class="p-6">
        <h2 class="text-2xl font-bold text-primary tracking-tight">Gym GOJO</h2>
      </div>
      <nav class="flex-1 px-4 space-y-2 mt-4">
        <router-link to="/home" class="flex items-center gap-3 px-4 py-3 rounded-lg hover:bg-gray-700 transition-colors" active-class="bg-gray-700 text-primary font-medium">
          📊 Dashboard
        </router-link>
        <router-link to="/clients" class="flex items-center gap-3 px-4 py-3 rounded-lg hover:bg-gray-700 transition-colors" active-class="bg-gray-700 text-primary font-medium">
          👥 Clientes
        </router-link>
        <router-link to="/memberships" class="flex items-center gap-3 px-4 py-3 rounded-lg hover:bg-gray-700 transition-colors" active-class="bg-gray-700 text-primary font-medium">
          🏋️ Suscripciones
        </router-link>
        <router-link to="/pos" class="flex items-center gap-3 px-4 py-3 rounded-lg hover:bg-gray-700 transition-colors" active-class="bg-gray-700 text-primary font-medium">
          🛒 Punto de Venta
        </router-link>
        <!-- Solo visible para Admin -->
        <template v-if="store.user?.role === 'admin'">
          <div class="pt-2 pb-1">
            <p class="px-4 text-xs font-semibold text-gray-500 uppercase tracking-wider">Administración</p>
          </div>
          <router-link to="/users" class="flex items-center gap-3 px-4 py-3 rounded-lg hover:bg-gray-700 transition-colors" active-class="bg-gray-700 text-primary font-medium">
            🔐 Personal y Roles
          </router-link>
        </template>
      </nav>
      <div class="p-4 border-t border-gray-700 bg-gray-800/30">
        <div class="flex flex-col px-4 pb-4 mb-2 border-b border-gray-700">
          <span class="text-sm font-bold text-white">{{ store.user?.full_name || 'Usuario' }}</span>
          <span class="text-xs text-primary capitalize">{{ store.user?.role || 'Recepcionista' }}</span>
        </div>
        <button @click="logout" class="w-full text-left px-4 py-2 text-sm text-red-400 hover:text-red-300 transition-colors flex items-center gap-2">
          <span>🚪</span> Cerrar Sesión
        </button>
      </div>
    </aside>

    <!-- Main Content -->
    <main class="flex-1 flex flex-col min-w-0 overflow-y-auto">
      <header class="bg-surface border-b border-gray-700 p-4 flex items-center justify-between md:hidden">
         <h2 class="text-xl font-bold text-primary">Gym GOJO</h2>
         <button class="text-gray-300">Menú</button>
      </header>
      <div class="p-8">
        <router-view />
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { useRouter } from 'vue-router'
import { useAuthStore } from '../../features/Auth/store/auth.store'

const router = useRouter()
const store = useAuthStore()

const logout = () => {
  store.logout()
  router.push('/login')
}
</script>
