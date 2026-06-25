import {useEffect, useState} from 'react'

type Status = 'checking' | 'connected' | 'disconnected'

export default function DbConnectionStatus() {
    const [status, setStatus] = useState<Status>('checking')
    const [lastChecked, setLastChecked] = useState<Date | null>(null)

    const check = async () => {
        setStatus('checking')
        try {
            const res = await fetch('http://localhost:8000/db-connection')
            const data: { db_connected: boolean } = await res.json()
            setStatus(data.db_connected ? 'connected' : 'disconnected')
        } catch {
            setStatus('disconnected')
        }
        setLastChecked(new Date())
    }

    useEffect(() => {
        check()
        const interval = setInterval(check, 15000)
        return () => clearInterval(interval)
    }, [])

    const dot: Record<Status, string> = {
        checking: '#888',
        connected: '#22c55e',
        disconnected: '#ef4444',
    }

    const label: Record<Status, string> = {
        checking: 'Checking…',
        connected: 'Connected',
        disconnected: 'Disconnected',
    }

    return (
        <>
            <h1>Financial Portfolio Tracker</h1>
            <div className="status-block">
                <h2>System Status</h2>
                <div style={styles.card}>
                    <div style={styles.row}>
                        <span style={{...styles.dot, background: dot[status]}}/>
                        <span style={styles.dbLabel}>PostgreSQL</span>
                        <span style={{...styles.statusText, color: dot[status]}}>{label[status]}</span>
                        <button onClick={check} style={styles.btn} disabled={status === 'checking'}>
                            Refresh
                        </button>
                    </div>
                    {lastChecked && (
                        <div style={styles.timestamp}>
                            Last checked: {lastChecked.toLocaleTimeString()}
                        </div>
                    )}
                </div>
            </div>
        </>
    )
}

const styles: Record<string, React.CSSProperties> = {
    card: {
        display: 'inline-flex',
        flexDirection: 'column',
        gap: 6,
        padding: '14px 20px',
        borderRadius: 10,
        background: '#1e1e2e',
        border: '1px solid #2e2e3e',
        boxShadow: '0 2px 8px rgba(0,0,0,0.3)',
        minWidth: 280,
    },
    row: {
        display: 'flex',
        alignItems: 'center',
        gap: 10,
    },
    dot: {
        width: 12,
        height: 12,
        borderRadius: '50%',
        flexShrink: 0,
        transition: 'background 0.3s',
    },
    dbLabel: {
        color: '#a0a0b0',
        fontSize: 14,
        fontFamily: 'monospace',
    },
    statusText: {
        fontSize: 14,
        fontWeight: 600,
        marginLeft: 'auto',
        transition: 'color 0.3s',
    },
    btn: {
        marginLeft: 10,
        padding: '4px 12px',
        fontSize: 12,
        borderRadius: 6,
        border: '1px solid #3e3e5e',
        background: '#2e2e4e',
        color: '#c0c0d0',
        cursor: 'pointer',
    },
    timestamp: {
        fontSize: 11,
        color: '#666',
    },
}
