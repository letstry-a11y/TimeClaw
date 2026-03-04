import { type ClassValue, clsx } from "clsx"
import { twMerge } from "tailwind-merge"

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs))
}

export function parseUtcDateString(dateString: string | undefined): Date {
  if (!dateString) return new Date();
  try {
    // Backend stores UTC time - just add Z suffix if missing
    if (!dateString.endsWith('Z') && !dateString.includes('+') && !dateString.includes('-', 10)) {
      return new Date(dateString + 'Z');
    }
    return new Date(dateString);
  } catch {
    return new Date();
  }
}

export function isSameDay(date1: Date | undefined, date2: Date | undefined): boolean {
  if (!date1 || !date2) return false;
  try {
    return (
      date1.getFullYear() === date2.getFullYear() &&
      date1.getMonth() === date2.getMonth() &&
      date1.getDate() === date2.getDate()
    );
  } catch {
    return false;
  }
}

export function toDateString(date: Date | undefined): string {
  if (!date) return '';
  try {
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, '0');
    const day = String(date.getDate()).padStart(2, '0');
    return `${year}-${month}-${day}`;
  } catch {
    return '';
  }
}

export function formatTimeOnly(dateString: string | undefined, locale: string = 'en-US'): string {
  if (!dateString) return '';
  try {
    const date = parseUtcDateString(dateString);
    return date.toLocaleTimeString(locale, { hour: '2-digit', minute: '2-digit', hour12: false });
  } catch {
    return '';
  }
}

export function formatHoursDecimal(minutes: number | undefined): string {
  if (!minutes || minutes <= 0) {
    return '0.0h';
  }
  const hours = minutes / 60;
  return `${hours.toFixed(1)}h`;
}

export function toDateTimeLocal(date: Date): string {
  const year = date.getFullYear();
  const month = String(date.getMonth() + 1).padStart(2, '0');
  const day = String(date.getDate()).padStart(2, '0');
  const hours = String(date.getHours()).padStart(2, '0');
  const minutes = String(date.getMinutes()).padStart(2, '0');
  return `${year}-${month}-${day}T${hours}:${minutes}`;
}

export function getToday(): Date {
  const now = new Date();
  return new Date(now.getFullYear(), now.getMonth(), now.getDate());
}

export function getCurrentYear(): number {
  return new Date().getFullYear();
}

export function getCurrentQuarter(): number {
  const month = new Date().getMonth();
  return Math.floor(month / 3) + 1;
}

export function getStatusLabel(status: string, locale: string = 'en-US'): string {
  const labels: Record<string, Record<string, string>> = {
    'en-US': {
      'NOT_STARTED': 'Not Started',
      'IN_PROGRESS': 'In Progress',
      'COMPLETED': 'Completed',
      'ARCHIVED': 'Archived'
    },
    'zh-CN': {
      'NOT_STARTED': '未开始',
      'IN_PROGRESS': '进行中',
      'COMPLETED': '已完成',
      'ARCHIVED': '已归档'
    }
  };
  return labels[locale]?.[status] || status;
}

export function getStatusColor(status: string): string {
  const colors: Record<string, string> = {
    'NOT_STARTED': 'bg-gray-100 text-gray-600',
    'IN_PROGRESS': 'bg-blue-100 text-blue-600',
    'COMPLETED': 'bg-green-100 text-green-600',
    'ARCHIVED': 'bg-yellow-100 text-yellow-600'
  };
  return colors[status] || 'bg-gray-100 text-gray-600';
}

export function formatDuration(minutes: number, locale: string = 'en-US'): string {
  if (!minutes || minutes <= 0) return '0h';
  const hours = Math.floor(minutes / 60);
  const mins = Math.round(minutes % 60);
  if (hours === 0) return `${mins}m`;
  if (mins === 0) return `${hours}h`;
  return `${hours}h ${mins}m`;
}

export function getWeekDates(date: Date): Date[] {
  const d = new Date(date);
  const day = d.getDay();
  const diff = d.getDate() - day + (day === 0 ? -6 : 1); // Adjust when day is Sunday
  const monday = new Date(d.setDate(diff));
  monday.setHours(0, 0, 0, 0);
  
  const weekDates: Date[] = [];
  for (let i = 0; i < 7; i++) {
    const day = new Date(monday);
    day.setDate(monday.getDate() + i);
    weekDates.push(day);
  }
  return weekDates;
}

export function formatWeekRange(dates: Date[], locale: string = 'en-US'): string {
  if (!dates || dates.length === 0) return '';
  const start = dates[0];
  const end = dates[6];
  const startMonth = start.toLocaleDateString(locale, { month: 'short' });
  const endMonth = end.toLocaleDateString(locale, { month: 'short' });
  
  if (startMonth === endMonth) {
    return `${start.getDate()} - ${end.getDate()} ${startMonth}`;
  }
  return `${start.getDate()} ${startMonth} - ${end.getDate()} ${endMonth}`;
}

export function formatDayHeader(date: Date, locale: string = 'en-US'): string {
  const dayName = date.toLocaleDateString(locale, { weekday: 'short' });
  const dayNum = date.getDate();
  return `${dayName}, ${dayNum}`;
}
