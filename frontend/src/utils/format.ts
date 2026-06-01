import dayjs from 'dayjs'

/**
 * Format date to YYYY-MM-DD
 */
export function formatDate(date: string | Date): string {
  return dayjs(date).format('YYYY-MM-DD')
}

/**
 * Format datetime to YYYY-MM-DD HH:mm:ss
 */
export function formatDateTime(date: string | Date): string {
  return dayjs(date).format('YYYY-MM-DD HH:mm:ss')
}

/**
 * Format currency to CNY
 */
export function formatCurrency(amount: number): string {
  return new Intl.NumberFormat('zh-CN', {
    style: 'currency',
    currency: 'CNY',
  }).format(amount)
}

/**
 * Format number with thousand separators
 */
export function formatNumber(num: number): string {
  return new Intl.NumberFormat('zh-CN').format(num)
}

/**
 * Calculate days until due date
 */
export function daysUntilDue(dueDate: string | Date): number {
  return dayjs(dueDate).diff(dayjs(), 'day')
}

/**
 * Check if overdue
 */
export function isOverdue(dueDate: string | Date): boolean {
  return dayjs(dueDate).isBefore(dayjs())
}
