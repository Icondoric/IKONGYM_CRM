import api from '../../../core/api'

export interface StaffUser {
    id: number
    email: string
    full_name: string
    role: string
    role_id?: number
    is_active: boolean
}

export interface StaffUserCreate {
    email: string
    full_name: string
    password: string
    role: string
    role_id?: number
}

export interface StaffUserUpdate {
    full_name?: string
    email?: string
    role?: string
    role_id?: number
    is_active?: boolean
    password?: string
}

export const UserService = {
    async getAll(): Promise<StaffUser[]> {
        const res = await api.get('/users')
        return res.data
    },
    async create(data: StaffUserCreate): Promise<StaffUser> {
        const res = await api.post('/users', data)
        return res.data
    },
    async update(id: number, data: StaffUserUpdate): Promise<StaffUser> {
        const res = await api.put(`/users/${id}`, data)
        return res.data
    },
    async deactivate(id: number): Promise<StaffUser> {
        const res = await api.delete(`/users/${id}`)
        return res.data
    }
}
