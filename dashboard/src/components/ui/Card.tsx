import type { ReactNode } from 'react'

export interface CardProps {
  title?: string
  subtitle?: string
  action?: ReactNode
  children: ReactNode
  className?: string
  contentClassName?: string
}

export function Card({
  title,
  subtitle,
  action,
  children,
  className = '',
  contentClassName = '',
}: CardProps) {
  const hasHeader = Boolean(title || subtitle || action)

  return (
    <section
      className={`flex flex-col rounded-lg border border-slate-800 bg-slate-900/85 ${className}`}
    >
      {hasHeader && (
        <header className="flex items-start justify-between gap-4 border-b border-slate-800/90 px-5 py-3.5">
          <div className="min-w-0">
            {title && (
              <h3 className="truncate text-sm font-semibold tracking-tight text-slate-100">
                {title}
              </h3>
            )}
            {subtitle && (
              <p className="mt-0.5 text-xs text-slate-400">{subtitle}</p>
            )}
          </div>
          {action && <div className="shrink-0">{action}</div>}
        </header>
      )}
      <div className={`flex-1 p-5 ${contentClassName}`}>{children}</div>
    </section>
  )
}
