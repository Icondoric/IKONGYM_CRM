<template>
  <div class="space-y-6">
    <div class="flex justify-between items-center pb-4 border-b border-gray-700">
      <h1 class="text-3xl font-bold">Gestión de Clientes</h1>
      <button @click="openModal" class="bg-primary hover:bg-emerald-600 text-white px-4 py-2 rounded-lg font-medium transition-colors">
        + Nuevo Cliente
      </button>
    </div>

    <!-- Buscador/Filtros -->
    <div class="flex gap-4">
      <input 
        type="text" 
        placeholder="Buscar por nombre o DNI..." 
        class="bg-surface border border-gray-700 rounded-lg px-4 py-2 w-full max-w-md focus:ring-2 focus:ring-primary focus:outline-none"
      />
    </div>

    <!-- Tabla -->
    <div class="bg-surface rounded-xl border border-gray-700 overflow-hidden">
      <table class="w-full text-left col-span-full">
        <thead class="bg-gray-800/50">
          <tr>
            <th class="px-6 py-4 text-sm font-semibold text-gray-300">DNI</th>
            <th class="px-6 py-4 text-sm font-semibold text-gray-300">Nombre</th>
            <th class="px-6 py-4 text-sm font-semibold text-gray-300">Contacto</th>
            <th class="px-6 py-4 text-sm font-semibold text-gray-300">Estado</th>
            <th class="px-6 py-4 text-sm font-semibold text-gray-300 text-right">Acciones</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-gray-700/50">
          <tr v-for="client in clientStore.clients" :key="client.id" class="hover:bg-gray-800/30 transition-colors">
            <td class="px-6 py-4 font-mono text-sm">{{ client.dni }}</td>
            <td class="px-6 py-4 font-medium">{{ client.first_name }} {{ client.last_name }}</td>
            <td class="px-6 py-4 text-gray-400 text-sm">
              <div v-if="client.phone">{{ client.phone }}</div>
              <div v-if="client.email">{{ client.email }}</div>
            </td>
            <td class="px-6 py-4">
              <span 
                class="px-2 py-1 text-xs font-semibold rounded-full"
                :class="client.is_active ? 'bg-emerald-500/10 text-emerald-400' : 'bg-red-500/10 text-red-400'"
              >
                {{ client.is_active ? 'Activo' : 'Inactivo' }}
              </span>
            </td>
            <td class="px-6 py-4 text-right space-x-3">
              <button class="text-secondary hover:text-blue-400 transition-colors">Editar</button>
            </td>
          </tr>

          <!-- Empty State -->
          <tr v-if="!clientStore.isLoading && clientStore.clients.length === 0">
            <td colspan="5" class="px-6 py-12 text-center text-gray-500">
              No hay clientes registrados en el sistema.
            </td>
          </tr>
          <!-- Loading State -->
          <tr v-if="clientStore.isLoading">
             <td colspan="5" class="px-6 py-12 text-center text-primary">
              Cargando información...
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Modal Nuevo Cliente -->
    <div v-if="isModalOpen" class="fixed inset-0 bg-black/50 flex items-center justify-center p-4 z-50">
      <div class="bg-surface rounded-xl p-6 w-full max-w-md border border-gray-700 shadow-xl">
        <h2 class="text-xl font-bold mb-4">Registrar Nuevo Cliente</h2>
        
        <form @submit.prevent="submitClient" class="space-y-4">
          <div>
            <label class="block text-sm font-medium text-gray-300 mb-1">DNI *</label>
            <input v-model="form.dni" type="text" required class="w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2 focus:ring-2 focus:ring-primary focus:outline-none" />
          </div>
          <div class="grid grid-cols-2 gap-4">
            <div>
              <label class="block text-sm font-medium text-gray-300 mb-1">Nombre *</label>
              <input v-model="form.first_name" type="text" required class="w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2 focus:ring-2 focus:ring-primary focus:outline-none" />
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-300 mb-1">Apellido *</label>
              <input v-model="form.last_name" type="text" required class="w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2 focus:ring-2 focus:ring-primary focus:outline-none" />
            </div>
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-300 mb-1">Email</label>
            <input v-model="form.email" type="email" class="w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2 focus:ring-2 focus:ring-primary focus:outline-none" />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-300 mb-1">Teléfono</label>
            <input v-model="form.phone" type="text" class="w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2 focus:ring-2 focus:ring-primary focus:outline-none" />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-300 mb-1">Fecha de Nacimiento *</label>
            <input v-model="form.birth_date" type="date" required class="w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2 focus:ring-2 focus:ring-primary focus:outline-none" />
          </div>
          <div v-if="clientStore.error" class="text-red-400 text-sm p-3 bg-red-400/10 rounded-lg">
            {{ clientStore.error }}
          </div>
          
          <div class="flex justify-end gap-3 mt-6">
            <button type="button" @click="closeModal" class="px-4 py-2 rounded-lg text-gray-300 hover:bg-gray-800 transition-colors">
              Cancelar
            </button>
            <button type="submit" :disabled="clientStore.isLoading" class="bg-primary hover:bg-emerald-600 disabled:opacity-50 text-white px-4 py-2 rounded-lg font-medium transition-colors">
              {{ clientStore.isLoading ? 'Guardando...' : 'Guardar Cliente' }}
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useClientStore } from '../store/client.store'

const clientStore = useClientStore()
const isModalOpen = ref(false)

const form = ref({
  dni: '',
  first_name: '',
  last_name: '',
  email: '',
  phone: '',
  birth_date: ''
})

const openModal = () => {
  isModalOpen.value = true
  // Reset form
  form.value = {
    dni: '',
    first_name: '',
    last_name: '',
    email: '',
    phone: '',
    birth_date: ''
  }
}

const closeModal = () => {
  isModalOpen.value = false
  clientStore.error = null
}

const submitClient = async () => {
  const success = await clientStore.addClient(form.value)
  if (success) {
    closeModal()
  }
}

onMounted(() => {
  clientStore.fetchClients()
})
</script>
