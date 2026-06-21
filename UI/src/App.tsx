import DbConnectionStatus from './components/DbConnectionStatus'
import './App.css'

export default function App() {
  return (
    <>
      <section id="center">
        <h1>Financial Portfolio Tracker</h1>
        <div className="status-block">
          <h2>System Status</h2>
          <DbConnectionStatus />
        </div>
      </section>
    </>
  )
}
