export default function StatsBar({ summary }) {
  if (!summary) return null;

  const total = summary.total || 1;
  const pct = (val) => `${((val / total) * 100).toFixed(1)}%`;

  const stats = [
    {
      label: 'Total Engines',
      value: summary.total,
      pill: 'Active',
      sub: 'Across FD001–FD004',
      cls: 'accent',
    },
    {
      label: 'Healthy',
      value: summary.healthy,
      pill: pct(summary.healthy),
      sub: 'RUL > 60 cycles',
      cls: 'healthy',
    },
    {
      label: 'Warning',
      value: summary.warning,
      pill: pct(summary.warning),
      sub: '30 – 60 cycles remaining',
      cls: 'warning',
    },
    {
      label: 'Critical',
      value: summary.critical,
      pill: pct(summary.critical),
      sub: 'RUL ≤ 30 cycles',
      cls: 'critical',
    },
    {
      label: 'Grounded',
      value: summary.grounded,
      pill: pct(summary.grounded),
      sub: 'Immediate overhaul (< 5)',
      cls: 'critical',
    },
  ];

  return (
    <div className="stats-bar">
      {stats.map((s, i) => (
        <div
          key={s.label}
          className={`stat-card fade-in fade-in-delay-${Math.min(i + 1, 4)}`}
          id={`stat-${s.cls}`}
        >
          <div className="stat-card-top">
            <span className="stat-label">{s.label}</span>
            <span className={`stat-pill ${s.cls}`}>{s.pill}</span>
          </div>
          <div>
            <div className="stat-value">{s.value}</div>
            <div className="stat-sub">{s.sub}</div>
          </div>
        </div>
      ))}
    </div>
  );
}
