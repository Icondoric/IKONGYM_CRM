<template>
  <div class="flex items-center justify-center min-h-screen bg-background">
    <div class="w-full max-w-md p-8 space-y-8 bg-surface rounded-2xl shadow-xl transition-all">
      <div class="text-center">
        <h2 class="mt-6 text-3xl font-extrabold text-white">Gym GOJO</h2>
        <p class="mt-2 text-sm text-gray-400">Ingresa a tu cuenta para continuar</p>
      </div>
      
      <form class="mt-8 space-y-6" @submit.prevent="handleLogin">
        <div class="rounded-md shadow-sm space-y-4">
          <div>
            <label for="email-address" class="sr-only">Correo electrónico</label>
            <input 
              id="email-address" 
              name="email" 
              type="email" 
              autocomplete="email" 
              required 
              v-model="email"
              class="appearance-none rounded-lg relative block w-full px-4 py-3 border border-gray-700 bg-background text-white placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-primary focus:border-primary focus:z-10 sm:text-sm transition-colors" 
              placeholder="Correo electrónico" 
            />
          </div>
          <div>
            <label for="password" class="sr-only">Contraseña</label>
            <input 
              id="password" 
              name="password" 
              type="password" 
              autocomplete="current-password" 
              required 
              v-model="password"
              class="appearance-none rounded-lg relative block w-full px-4 py-3 border border-gray-700 bg-background text-white placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-primary focus:border-primary focus:z-10 sm:text-sm transition-colors" 
              placeholder="Contraseña" 
            />
          </div>
        </div>

          <div>
          <p v-if="errorMessage" class="text-red-500 text-sm text-center mb-4 font-medium">{{ errorMessage }}</p>
          <button 
            type="submit" 
            :disabled="isLoading"
            class="group relative w-full flex justify-center py-3 px-4 border border-transparent text-sm font-medium rounded-lg text-white bg-primary hover:bg-emerald-600 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary focus:ring-offset-background transition-colors hover:scale-[1.02] active:scale-95 duration-200 disabled:opacity-50 disabled:hover:scale-100 disabled:cursor-not-allowed"
          >
            <span v-if="isLoading">Cargando...</span>
            <span v-else>Iniciar Sesión</span>
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../store/auth.store'
import { AuthService } from '../services/auth.service'

const email = ref('')
const password = ref('')
const router = useRouter()
const store = useAuthStore()
const isLoading = ref(false)
const errorMessage = ref('')

const handleLogin = async () => {
  try {
    isLoading.value = true
    errorMessage.value = ''
    
    const data = await AuthService.login(email.value, password.value)    
    store.setToken(data.access_token)
    
    router.push({ name: 'home' })
  } catch (error: any) {
    if (error.response?.data?.detail) {
      errorMessage.value = error.response.data.detail
    } else {
      errorMessage.value = 'Error al conectar con el servidor.'
    }
  } finally {
    isLoading.value = false
  }
}
</script>
