<template>
  <div class="space-y-6">
    <!-- Header -->
    <div class="flex justify-between items-center pb-4 border-b border-gray-700">
      <div>
        <h1 class="text-3xl font-bold">Personal</h1>
        <p class="text-gray-400 text-sm mt-1">Gestiona los empleados y sus roles de acceso al sistema</p>
      </div>
      <button @click="openCreateUser" class="bg-primary hover:bg-emerald-600 text-white px-4 py-2 rounded-lg font-medium transition-colors">
        + Nuevo Usuario
      </button>
    </div>

    <!-- Tabs -->
    <div class="flex gap-4 border-b border-gray-700">
      <button
        v-for="tab in tabs" :key="tab.id"
        @click="activeTab = tab.id"
        class="pb-3 px-1 text-sm font-medium transition-colors"
        :class="activeTab === tab.id ? 'border-b-2 border-primary text-primary' : 'text-gray-400 hover:text-white'"
      >{{ tab.label }}</button>
    </div>

    <!-- TAB: USUARIOS -->
    <div v-if="activeTab === 'users'" class="space-y-4">
      <div class="bg-surface rounded-xl border border-gray-700 overflow-hidden">
        <table class="w-full text-left">
          <thead class="bg-gray-800/50">
            <tr>
              <th class="px-6 py-4 text-sm font-semibold text-gray-300">Nombre</th>
              <th class="px-6 py-4 text-sm font-semibold text-gray-300">Email</th>
              <th class="px-6 py-4 text-sm font-semibold text-gray-300">Rol</th>
              <th class="px-6 py-4 text-sm font-semibold text-gray-300">Estado</th>
              <th class="px-6 py-4 text-sm font-semibold text-gray-300 text-right">Acciones</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-gray-700/50">
            <tr v-for="user in users" :key="user.id" class="hover:bg-gray-800/30 transition-colors">
              <td class="px-6 py-4 font-medium">{{ user.full_name }}</td>
              <td class="px-6 py-4 text-gray-400 text-sm">{{ user.email }}</td>
              <td class="px-6 py-4">
                <span class="px-2 py-1 text-xs font-semibold rounded-full"
                  :class="user.role === 'admin' ? 'bg-purple-500/10 text-purple-400' : 'bg-blue-500/10 text-blue-400'">
                  {{ user.role }}
                </span>
              </td>
              <td class="px-6 py-4">
                <span class="px-2 py-1 text-xs font-semibold rounded-full"
                  :class="user.is_active ? 'bg-emerald-500/10 text-emerald-400' : 'bg-red-500/10 text-red-400'">
                  {{ user.is_active ? 'Activo' : 'Inactivo' }}
                </span>
              </td>
              <td class="px-6 py-4 text-right">
                <button @click="deactivateUser(user.id)" class="text-red-400 hover:text-red-300 text-sm transition-colors">
                  Desactivar
                </button>
              </td>
            </tr>
            <tr v-if="!isLoading && users.length === 0">
              <td colspan="5" class="px-6 py-12 text-center text-gray-500">No hay usuarios registrados.</td>
            </tr>
            <tr v-if="isLoading">
              <td colspan="5" class="px-6 py-12 text-center text-primary">Cargando...</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- TAB: ROLES -->
    <div v-if="activeTab === 'roles'" class="space-y-4">
      <div class="flex justify-end">
        <button @click="openCreateRole" class="bg-secondary hover:bg-blue-600 text-white px-4 py-2 rounded-lg font-medium transition-colors text-sm">
          + Nuevo Rol
        </button>
      </div>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div v-for="role in roles" :key="role.id"
          class="bg-surface border border-gray-700 rounded-xl p-5 space-y-3">
          <div class="flex items-start justify-between">
            <div>
              <h3 class="font-semibold text-white">{{ role.name }}</h3>
              <p class="text-sm text-gray-400">{{ role.description }}</p>
            </div>
          </div>
          <div class="space-y-1">
            <p class="text-xs text-gray-500 uppercase tracking-wider">Permisos</p>
            <div class="flex flex-wrap gap-2">
              <span v-for="perm in role.permissions" :key="perm.module"
                class="text-xs bg-gray-800 rounded-md px-2 py-1">
                <span class="font-medium capitalize">{{ perm.module }}</span>:
                <span class="text-emerald-400" v-if="perm.can_view">Ver</span>
                <span class="text-blue-400 ml-1" v-if="perm.can_create">Crear</span>
                <span class="text-yellow-400 ml-1" v-if="perm.can_edit">Editar</span>
                <span class="text-red-400 ml-1" v-if="perm.can_delete">Eliminar</span>
              </span>
            </div>
          </div>
        </div>
        <div v-if="!isLoading && roles.length === 0" class="col-span-2 text-center text-gray-500 py-12">
          No hay roles configurados.
        </div>
      </div>
    </div>

    <!-- MODAL: Crear Usuario -->
    <div v-if="showUserModal" class="fixed inset-0 bg-black/50 flex items-center justify-center p-4 z-50">
      <div class="bg-surface rounded-xl p-6 w-full max-w-md border border-gray-700 shadow-xl">
        <h2 class="text-xl font-bold mb-4">Nuevo Empleado</h2>
        <form @submit.prevent="submitUser" class="space-y-4">
          <div>
            <label class="block text-sm font-medium text-gray-300 mb-1">Nombre Completo *</label>
            <input v-model="userForm.full_name" type="text" required class="w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2 focus:ring-2 focus:ring-primary focus:outline-none" />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-300 mb-1">Email *</label>
            <input v-model="userForm.email" type="email" required class="w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2 focus:ring-2 focus:ring-primary focus:outline-none" />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-300 mb-1">Contraseña *</label>
            <input v-model="userForm.password" type="password" required class="w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2 focus:ring-2 focus:ring-primary focus:outline-none" />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-300 mb-1">Tipo de Acceso</label>
            <select v-model="userForm.role" class="w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2 focus:ring-2 focus:ring-primary focus:outline-none">
              <option value="recepcionista">Recepcionista</option>
              <option value="admin">Administrador</option>
            </select>
          </div>
          <div v-if="roles.length > 0">
            <label class="block text-sm font-medium text-gray-300 mb-1">Rol Dinámico (Permisos)</label>
            <select v-model="userForm.role_id" class="w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2 focus:ring-2 focus:ring-primary focus:outline-none">
              <option :value="undefined">Sin rol específico</option>
              <option v-for="r in roles" :key="r.id" :value="r.id">{{ r.name }}</option>
            </select>
          </div>
          <div v-if="error" class="text-red-400 text-sm p-3 bg-red-400/10 rounded-lg">{{ error }}</div>
          <div class="flex justify-end gap-3 mt-6">
            <button type="button" @click="showUserModal = false" class="px-4 py-2 rounded-lg text-gray-300 hover:bg-gray-800 transition-colors">Cancelar</button>
            <button type="submit" :disabled="isLoading" class="bg-primary hover:bg-emerald-600 disabled:opacity-50 text-white px-4 py-2 rounded-lg font-medium transition-colors">
              {{ isLoading ? 'Guardando...' : 'Crear Usuario' }}
            </button>
          </div>
        </form>
      </div>
    </div>

    <!-- MODAL: Crear Rol -->
    <div v-if="showRoleModal" class="fixed inset-0 bg-black/50 flex items-center justify-center p-4 z-50">
      <div class="bg-surface rounded-xl p-6 w-full max-w-lg border border-gray-700 shadow-xl">
        <h2 class="text-xl font-bold mb-4">Nuevo Rol de Acceso</h2>
        <form @submit.prevent="submitRole" class="space-y-4">
          <div>
            <label class="block text-sm font-medium text-gray-300 mb-1">Nombre del Rol *</label>
            <input v-model="roleForm.name" type="text" required placeholder="ej: Entrenador Senior" class="w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2 focus:ring-2 focus:ring-primary focus:outline-none" />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-300 mb-1">Descripción</label>
            <input v-model="roleForm.description" type="text" placeholder="Breve descripción del cargo" class="w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-2 focus:ring-2 focus:ring-primary focus:outline-none" />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-300 mb-2">Permisos por Módulo</label>
            <div class="space-y-3">
              <div v-for="mod in availableModules" :key="mod.id"
                class="bg-gray-800/50 rounded-lg p-3 border border-gray-700">
                <div class="flex items-center gap-2 mb-2">
                  <span class="font-medium capitalize text-sm">{{ mod.label }}</span>
                </div>
                <div class="flex flex-wrap gap-3">
                  <label v-for="perm in mod.perms" :key="perm.key" class="flex items-center gap-1 text-xs text-gray-300 cursor-pointer">
                    <input type="checkbox" v-model="roleForm.permissions[mod.id][perm.key]" class="rounded accent-emerald-500">
                    {{ perm.label }}
                  </label>
                </div>
              </div>
            </div>
          </div>
          <div v-if="error" class="text-red-400 text-sm p-3 bg-red-400/10 rounded-lg">{{ error }}</div>
          <div class="flex justify-end gap-3 mt-6">
            <button type="button" @click="showRoleModal = false" class="px-4 py-2 rounded-lg text-gray-300 hover:bg-gray-800 transition-colors">Cancelar</button>
            <button type="submit" :disabled="isLoading" class="bg-primary hover:bg-emerald-600 disabled:opacity-50 text-white px-4 py-2 rounded-lg font-medium transition-colors">
              {{ isLoading ? 'Guardando...' : 'Crear Rol' }}
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, reactive } from 'vue'
import { UserService, type StaffUser, type StaffUserCreate } from '../services/user.service'
import { RoleService, type Role, type RoleCreate } from '../services/role.service'

// State
const users = ref<StaffUser[]>([])
const roles = ref<Role[]>([])
const isLoading = ref(false)
const error = ref<string | null>(null)
const activeTab = ref('users')
const showUserModal = ref(false)
const showRoleModal = ref(false)

const tabs = [
  { id: 'users', label: 'Empleados' },
  { id: 'roles', label: 'Roles y Permisos' },
]

const availableModules = [
  { id: 'clients',     label: 'Clientes',       perms: [{key:'can_view',label:'Ver'},{key:'can_create',label:'Crear'},{key:'can_edit',label:'Editar'},{key:'can_delete',label:'Eliminar'}] },
  { id: 'memberships', label: 'Suscripciones',   perms: [{key:'can_view',label:'Ver'},{key:'can_create',label:'Cobrar'},{key:'can_edit',label:'Editar Planes'}] },
  { id: 'pos',         label: 'Punto de Venta',  perms: [{key:'can_view',label:'Ver'},{key:'can_create',label:'Vender'},{key:'can_edit',label:'Editar Productos'}] },
  { id: 'access',      label: 'Control Acceso',  perms: [{key:'can_view',label:'Ver'},{key:'can_create',label:'Registrar'}] },
]

const userForm = reactive<StaffUserCreate>({
  email: '', full_name: '', password: '', role: 'recepcionista', role_id: undefined
})

type PermissionSet = { can_view: boolean; can_create: boolean; can_edit: boolean; can_delete: boolean; [key: string]: boolean }

const roleForm = reactive({
  name: '',
  description: '',
  permissions: Object.fromEntries(
    availableModules.map(m => [m.id, { can_view: false, can_create: false, can_edit: false, can_delete: false } as PermissionSet])
  ) as Record<string, PermissionSet>
})

// Actions
const fetchAll = async () => {
  isLoading.value = true
  try {
    [users.value, roles.value] = await Promise.all([UserService.getAll(), RoleService.getAll()])
  } catch (e) {
    error.value = 'Error al cargar los datos.'
  } finally {
    isLoading.value = false
  }
}

const openCreateUser = () => {
  Object.assign(userForm, { email: '', full_name: '', password: '', role: 'recepcionista', role_id: undefined })
  error.value = null
  showUserModal.value = true
}

const submitUser = async () => {
  isLoading.value = true
  error.value = null
  try {
    const newUser = await UserService.create(userForm)
    users.value.unshift(newUser)
    showUserModal.value = false
  } catch (e: any) {
    error.value = e.response?.data?.detail || 'Error al crear el usuario.'
  } finally {
    isLoading.value = false
  }
}

const deactivateUser = async (id: number) => {
  if (!confirm('¿Desactivar este usuario?')) return
  try {
    await UserService.deactivate(id)
    const idx = users.value.findIndex(u => u.id === id)
    if (idx !== -1) users.value[idx].is_active = false
  } catch (e) {
    alert('Error al desactivar el usuario.')
  }
}

const openCreateRole = () => {
  roleForm.name = ''
  roleForm.description = ''
  availableModules.forEach(m => {
    roleForm.permissions[m.id] = { can_view: false, can_create: false, can_edit: false, can_delete: false }
  })
  error.value = null
  showRoleModal.value = true
}

const submitRole = async () => {
  isLoading.value = true
  error.value = null
  try {
    const payload: RoleCreate = {
      name: roleForm.name,
      description: roleForm.description,
      permissions: availableModules.map(m => ({
        module: m.id,
        ...roleForm.permissions[m.id]
      }))
    }
    const newRole = await RoleService.create(payload)
    roles.value.unshift(newRole)
    showRoleModal.value = false
  } catch (e: any) {
    error.value = e.response?.data?.detail || 'Error al crear el rol.'
  } finally {
    isLoading.value = false
  }
}

onMounted(fetchAll)
</script>
