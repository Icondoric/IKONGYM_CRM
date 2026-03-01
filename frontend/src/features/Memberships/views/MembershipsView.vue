<template>
  <div class="space-y-6">
    <div class="flex justify-between items-center pb-4 border-b border-gray-700">
      <div>
        <h1 class="text-3xl font-bold">Cobros y Suscripciones</h1>
        <p class="text-gray-400 mt-2">Registra nuevos pagos o visualiza el estado actual de los clientes.</p>
      </div>
      <button @click="openPaymentModal" class="bg-primary hover:bg-emerald-600 text-white px-4 py-2 rounded-lg font-medium transition-colors">
        + Registrar Pago
      </button>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
      
      <!-- Listado de Planes (Catálogo) -->
      <div class="lg:col-span-1 space-y-4">
        <h2 class="text-xl font-semibold mb-4 text-gray-200">Planes Disponibles</h2>
        
        <div v-if="store.isLoading" class="text-primary text-sm">Cargando planes...</div>
        <div v-else-if="store.types.length === 0" class="text-gray-500 text-sm italic">
          No hay planes configurados.
        </div>
        
        <div 
          v-for="plan in store.types" 
          :key="plan.id"
          class="bg-surface border border-gray-700 p-5 rounded-xl hover:border-gray-500 transition-colors"
        >
          <div class="flex justify-between items-start mb-2">
            <h3 class="font-bold text-lg text-emerald-400">{{ plan.name }}</h3>
            <span class="bg-gray-700 text-gray-300 text-xs px-2 py-1 rounded">{{ plan.duration_days }} días</span>
          </div>
          <p class="text-xl font-black">${{ plan.price.toFixed(2) }}</p>
        </div>
      </div>

        <div class="lg:col-span-2">
         <div 
            class="bg-surface border rounded-xl p-6 h-full flex flex-col items-center justify-center min-h-[400px] transition-colors duration-300"
            :class="{
              'border-gray-700': !accessStore.lastVerification && !accessStore.error,
              'border-emerald-500 bg-emerald-900/20': accessStore.lastVerification?.granted,
              'border-red-500 bg-red-900/20': accessStore.lastVerification !== null && !accessStore.lastVerification.granted || accessStore.error
            }"
         >
            <div class="text-center max-w-md space-y-4 w-full">
               
               <!-- Ícono dinámico -->
               <div 
                  class="w-20 h-20 rounded-full flex items-center justify-center mx-auto mb-4 transition-colors duration-300"
                  :class="{
                    'bg-gray-800 text-gray-500': !accessStore.lastVerification && !accessStore.error,
                    'bg-emerald-500 text-white shadow-[0_0_30px_rgba(16,185,129,0.5)]': accessStore.lastVerification?.granted,
                    'bg-red-500 text-white shadow-[0_0_30px_rgba(239,68,68,0.5)]': accessStore.lastVerification !== null && !accessStore.lastVerification.granted || accessStore.error
                  }"
               >
                 <svg v-if="!accessStore.lastVerification && !accessStore.error" class="w-10 h-10" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                   <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v1m6 11h2m-6 0h-2v4m0-11v3m0 0h.01M12 12h4.01M16 20h4M4 12h4m12 0h.01M5 8h2a1 1 0 001-1V5a1 1 0 00-1-1H5a1 1 0 00-1 1v2a1 1 0 001 1zm12 0h2a1 1 0 001-1V5a1 1 0 00-1-1h-2a1 1 0 00-1 1v2a1 1 0 001 1zM5 20h2a1 1 0 001-1v-2a1 1 0 00-1-1H5a1 1 0 00-1 1v2a1 1 0 001 1z" />
                 </svg>
                 <svg v-else-if="accessStore.lastVerification?.granted" class="w-10 h-10" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7" />
                 </svg>
                 <svg v-else class="w-10 h-10" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
                 </svg>
               </div>
               
               <h3 class="text-2xl font-bold text-white">Lector de Pagos</h3>
               
               <div v-if="accessStore.lastVerification" class="py-2">
                  <p class="text-lg font-medium" :class="accessStore.lastVerification.granted ? 'text-emerald-400' : 'text-red-400'">
                    {{ accessStore.lastVerification.message }}
                  </p>
                  <p v-if="accessStore.lastVerification.client_name" class="text-gray-300 mt-1">
                    Cliente: {{ accessStore.lastVerification.client_name }}
                  </p>
                  <p v-if="accessStore.lastVerification.granted" class="text-emerald-500 text-sm mt-1 font-bold">
                    Días restantes: {{ accessStore.lastVerification.remaining_days }}
                  </p>
               </div>
               <div v-else-if="accessStore.error" class="py-2">
                   <p class="text-lg font-medium text-red-400">{{ accessStore.error }}</p>
               </div>
               <p v-else class="text-gray-400 text-sm">Escanea el DNI o selecciona un cliente para ver su estado actual de mora.</p>
               
               <div class="pt-4">
                 <form @submit.prevent="handleScan">
                  <input 
                    v-model="scanInput"
                    type="text" 
                    :disabled="accessStore.isLoading"
                    placeholder="Ingrese el DNI del Cliente..." 
                    class="bg-gray-900 border border-gray-700 rounded-lg px-4 py-3 w-full text-center text-lg tracking-widest focus:ring-2 focus:ring-primary focus:outline-none"
                    autofocus
                  />
                 </form>
               </div>
            </div>
         </div>
      </div>

    </div>

    <!-- Modal Form -->
    <div v-if="isPaymentModalOpen" class="fixed inset-0 bg-black/50 flex items-center justify-center p-4 z-50">
      <div class="bg-surface rounded-xl p-6 w-full max-w-md border border-gray-700 shadow-xl">
        <h2 class="text-xl font-bold mb-4">Registrar Pago</h2>
        
        <form @submit.prevent="submitPayment" class="space-y-4">
          <div>
            <label class="block text-sm font-medium text-gray-300 mb-1">ID del Cliente *</label>
            <input v-model="form.client_id" type="number" required class="w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2 focus:ring-2 focus:ring-primary focus:outline-none" placeholder="ID del cliente..." />
            <p class="text-xs text-gray-500 mt-1">En el futuro esto será un buscador desplegable por DNI/Nombre.</p>
          </div>
          <div>
             <label class="block text-sm font-medium text-gray-300 mb-1">Plan de Suscripción *</label>
             <select v-model="form.membership_type_id" @change="updatePrice" required class="w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2 focus:ring-2 focus:ring-primary focus:outline-none">
                <option value="" disabled>Seleccione un plan</option>
                <option v-for="plan in store.types" :key="plan.id" :value="plan.id">
                   {{ plan.name }} - ${{ plan.price }}
                </option>
             </select>
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-300 mb-1">Monto Pagado *</label>
            <input v-model="form.amount_paid" type="number" step="0.01" required class="w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2 focus:ring-2 focus:ring-primary focus:outline-none" />
          </div>
          <div>
             <label class="block text-sm font-medium text-gray-300 mb-1">Notas (Opcional)</label>
             <textarea v-model="form.notes" class="w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2 focus:ring-2 focus:ring-primary focus:outline-none" rows="2"></textarea>
          </div>
          <div v-if="store.error" class="text-red-400 text-sm p-3 bg-red-400/10 rounded-lg">
            {{ store.error }}
          </div>
          
          <div class="flex justify-end gap-3 mt-6">
            <button type="button" @click="closePaymentModal" class="px-4 py-2 rounded-lg text-gray-300 hover:bg-gray-800 transition-colors">
              Cancelar
            </button>
            <button type="submit" :disabled="store.isLoading" class="bg-primary hover:bg-emerald-600 disabled:opacity-50 text-white px-4 py-2 rounded-lg font-medium transition-colors">
              {{ store.isLoading ? 'Procesando...' : 'Realiar Cobro' }}
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useMembershipStore } from '../store/membership.store'
import { useAccessStore } from '../../Access/store/access.store'

const store = useMembershipStore()
const accessStore = useAccessStore()
const scanInput = ref('')
const isPaymentModalOpen = ref(false)

const form = ref({
   client_id: '',
   membership_type_id: '',
   amount_paid: '',
   notes: ''
})

const openPaymentModal = () => {
   isPaymentModalOpen.value = true
   form.value = {
      client_id: '',
      membership_type_id: '',
      amount_paid: '',
      notes: ''
   }
}

const closePaymentModal = () => {
   isPaymentModalOpen.value = false
   store.error = null
}

const updatePrice = () => {
   const selectedPlan = store.types.find(p => p.id === Number(form.value.membership_type_id))
   if (selectedPlan) {
      form.value.amount_paid = selectedPlan.price.toString()
   }
}

const submitPayment = async () => {
   const success = await store.addPayment({
      client_id: Number(form.value.client_id),
      membership_type_id: Number(form.value.membership_type_id),
      amount_paid: Number(form.value.amount_paid),
      notes: form.value.notes || undefined
   })
   if (success) {
      alert("Pago registrado exitosamente")
      closePaymentModal()
   }
}

const handleScan = async () => {
   if (!scanInput.value.trim()) return
   
   await accessStore.verify(scanInput.value)
   
   // Limpiar input tras escaneo exitoso o fallido para prepararse para la sgte lectura
   scanInput.value = ''
   
   // Ocultar mensaje después de 5 segundos
   setTimeout(() => {
     accessStore.clearVerification()
   }, 5000)
}

onMounted(() => {
  store.fetchTypes()
})
</script>
