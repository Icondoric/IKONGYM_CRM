import api from '../../../core/api'

export interface Permission {
    id: number
    module: string
    can_view: boolean
    can_create: boolean
    can_edit: boolean
    can_delete: boolean
}

export interface Role {
    id: number
    name: string
    description?: string
    is_active: boolean
    permissions: Permission[]
}

export interface RoleCreate {
    name: string
    description?: string
    permissions: Omit<Permission, 'id' | 'role_id'>[]
}

export const RoleService = {
    async getAll(): Promise<Role[]> {
        const res = await api.get('/roles')
        return res.data
    },
    async create(data: RoleCreate): Promise<Role> {
        const res = await api.post('/roles', data)
        return res.data
    },
    async update(id: number, data: Partial<RoleCreate>): Promise<Role> {
        const res = await api.put(`/roles/${id}`, data)
        return res.data
    },
    async delete(id: number): Promise<Role> {
        const res = await api.delete(`/roles/${id}`)
        return res.data
    }
}
