<template>
  <div>
    <h1 class="text-3xl font-bold mb-6">Dashboard Administrativo</h1>
    
    <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
      <!-- Estadísticas Base -->
      <div class="bg-surface border border-gray-700 p-6 rounded-xl">
        <h3 class="text-gray-400 font-medium text-sm mb-1">Clientes Activos</h3>
        <p class="text-3xl font-bold text-white">---</p>
      </div>
      <div class="bg-surface border border-gray-700 p-6 rounded-xl">
        <h3 class="text-gray-400 font-medium text-sm mb-1">Ingresos del Día</h3>
        <p class="text-3xl font-bold text-white">$---</p>
      </div>
      <div class="bg-surface border border-gray-700 p-6 rounded-xl">
        <h3 class="text-gray-400 font-medium text-sm mb-1">Membresías por Vencer</h3>
        <p class="text-3xl font-bold text-orange-400">---</p>
      </div>
    </div>

    <div class="bg-surface border border-gray-700 rounded-xl p-8 text-center mt-8">
      <h2 class="text-xl font-medium text-gray-300 mb-2">Bienvenido al Sistema de Gestión Gym GOJO</h2>
      <p class="text-gray-500">Utilice el menú lateral para navegar por los módulos de Clientes, Suscripciones y Punto de Venta.</p>
    </div>
  </div>
</template>

<script setup lang="ts">
// Futuro: Aquí cargaremos estadísticas reales desde un dashboard.service
</script>
