<template>
  <div class="h-[calc(100vh-80px)] flex gap-6 overflow-hidden">
    
    <!-- Lado Izquierdo: Catálogo de Productos -->
    <div class="flex-1 flex flex-col overflow-hidden">
      <div class="flex justify-between items-center pb-4">
        <h1 class="text-3xl font-bold">Punto de Venta</h1>
        <div class="relative">
           <input 
              type="text" 
              placeholder="Buscar producto..." 
              class="bg-surface border border-gray-700 rounded-lg px-4 py-2 w-64 focus:ring-2 focus:ring-primary focus:outline-none"
           />
        </div>
      </div>
      
      <div v-if="posStore.isLoading && posStore.products.length === 0" class="flex-1 flex items-center justify-center">
         <span class="text-primary">Cargando catálogo...</span>
      </div>

      <div v-else class="flex-1 overflow-y-auto pr-2 pb-4">
        <div class="grid grid-cols-2 md:grid-cols-3 xl:grid-cols-4 gap-4">
          <!-- TODO: Add dynamic products based on Image URLs, using generic boxes for now -->
          <div 
             v-for="product in posStore.products"
             :key="product.id"
             @click="addToCart(product)"
             class="bg-surface border border-gray-700 rounded-xl overflow-hidden hover:border-primary hover:cursor-pointer transition-colors group flex flex-col h-48"
             :class="{'opacity-50 pointer-events-none': product.stock <= 0}"
          >
             <div class="flex-1 bg-gray-800 flex items-center justify-center text-gray-500 text-3xl group-hover:bg-gray-700 transition-colors">
                <!-- Imagen Placeholder si no hay URL real -->
                <span v-if="product.image_url">IMG</span>
                <span v-else>📦</span>
             </div>
             <div class="p-3 border-t border-gray-700 bg-surface">
                <div class="flex justify-between items-start mb-1">
                   <h3 class="font-bold text-sm line-clamp-1 flex-1" :title="product.name">{{ product.name }}</h3>
                   <span class="font-black text-emerald-400 ml-2">${{ product.price.toFixed(2) }}</span>
                </div>
                <div class="text-xs" :class="product.stock > 5 ? 'text-gray-400' : 'text-orange-400 font-bold'">
                   {{ product.stock > 0 ? `Stock: ${product.stock}` : 'Agotado' }}
                </div>
             </div>
          </div>
          
          <div v-if="posStore.products.length === 0" class="col-span-full py-12 text-center text-gray-500">
             No hay productos disponibles en el inventario activo.
          </div>
        </div>
      </div>
    </div>

    <!-- Lado Derecho: Carrito de Compras (Ticket) -->
    <div class="w-96 flex flex-col bg-surface border border-gray-700 rounded-xl overflow-hidden shrink-0">
       <div class="p-4 bg-gray-800/50 border-b border-gray-700 flex justify-between items-center shrink-0">
          <h2 class="font-bold text-lg">Ticket de Venta</h2>
          <button @click="clearCart" class="text-xs text-red-400 hover:text-red-300 transition-colors px-2 py-1" v-if="posStore.cart.length > 0">
             Limpiar
          </button>
       </div>
       
       <div class="flex-1 p-4 overflow-y-auto">
          <div v-if="posStore.cart.length === 0" class="h-full flex flex-col items-center justify-center text-gray-500 text-center space-y-3">
             <span class="text-4xl text-gray-600">🛒</span>
             <p>Su carrito está vacío</p>
             <p class="text-sm">Seleccione productos del catálogo para comenzar una venta.</p>
          </div>
          
          <div v-else class="space-y-4">
             <div v-for="item in posStore.cart" :key="item.product.id" class="flex items-center justify-between border-b border-gray-700/50 pb-3">
                <div class="flex-1 pr-2">
                   <p class="font-bold text-sm">{{ item.product.name }}</p>
                   <p class="text-xs text-gray-400">${{ item.product.price.toFixed(2) }} c/u</p>
                </div>
                <!-- Incrementadores -->
                <div class="flex items-center space-x-2 bg-gray-800 rounded-lg shrink-0">
                   <button class="w-8 h-8 flex items-center justify-center text-gray-400 hover:text-white" @click="removeItem(item.product.id)">-</button>
                   <span class="w-4 text-center text-sm font-bold">{{ item.quantity }}</span>
                   <button class="w-8 h-8 flex items-center justify-center text-primary font-bold hover:text-emerald-300" @click="addToCart(item.product)">+</button>
                </div>
                <div class="w-16 text-right shrink-0">
                   <p class="font-bold text-emerald-400">${{ (item.quantity * item.product.price).toFixed(2) }}</p>
                </div>
             </div>
          </div>
       </div>
       
       <!-- Panel de Totales y Cobro -->
       <div class="p-4 border-t border-gray-700 bg-gray-800/30 shrink-0">
          <div class="flex justify-between items-center mb-4">
             <span class="text-gray-400">Total a Cobrar</span>
             <span class="text-3xl font-black text-white">${{ posStore.cartTotal.toFixed(2) }}</span>
          </div>
          <button 
             @click="checkout"
             :disabled="posStore.cart.length === 0 || posStore.isLoading"
             class="w-full py-4 rounded-xl font-bold text-lg transition-all"
             :class="posStore.cart.length > 0 && !posStore.isLoading ? 'bg-primary hover:bg-emerald-600 text-white hover:scale-[1.02] active:scale-95 shadow-[0_4px_20px_rgba(16,185,129,0.3)]' : 'bg-gray-700 text-gray-500 cursor-not-allowed'"
          >
             <span v-if="posStore.isLoading">Procesando...</span>
             <span v-else>Cobrar Completado</span>
          </button>
          <p v-if="posStore.error" class="text-red-400 text-xs mt-3 text-center">{{ posStore.error }}</p>
       </div>
    </div>

  </div>
</template>

<script setup lang="ts">
import { onMounted } from 'vue'
import { usePosStore } from '../store/pos.store'
import type { Product } from '../services/pos.service'

const posStore = usePosStore()

onMounted(() => {
   posStore.fetchProducts()
})

const addToCart = (product: Product) => {
   posStore.addToCart(product)
}

const clearCart = () => {
   posStore.clearCart()
}

const removeItem = (productId: number) => {
   // Para simplificar: Removemos por completo. En UI avanzadas podríamos restar 1 solamente.
   posStore.removeFromCart(productId)
}

const checkout = async () => {
   const success = await posStore.checkout()
   if (success) {
      alert("¡Venta finalizada exitosamente! Los inventarios han sido descontados.")
   }
}
</script>
