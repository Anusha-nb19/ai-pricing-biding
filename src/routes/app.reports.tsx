import { createFileRoute } from "@tanstack/react-router";
import { PageHeader } from "@/components/PageHeader";
import {
  ResponsiveContainer,
  AreaChart,
  Area,
  CartesianGrid,
  XAxis,
  YAxis,
  Tooltip,
  PieChart,
  Pie,
  Cell,
  Legend,
  BarChart,
  Bar,
} from "recharts";
import { monthlySales, customerTypeDist, avgPriceByBrand, topConfigs } from "@/lib/mock-data";

export const Route = createFileRoute("/app/reports")({
  component: ReportsPage,
});

const COLORS = ["oklch(0.55 0.20 255)", "oklch(0.70 0.15 190)", "oklch(0.65 0.20 285)", "oklch(0.75 0.15 160)", "oklch(0.65 0.18 220)"];

function ChartCard({ title, subtitle, children }: { title: string; subtitle?: string; children: React.ReactNode }) {
  return (
    <div className="rounded-xl border border-border bg-card p-5 shadow-sm">
      <div className="mb-4">
        <h3 className="text-sm font-semibold text-foreground">{title}</h3>
        {subtitle && <p className="text-xs text-muted-foreground">{subtitle}</p>}
      </div>
      <div className="h-72">{children}</div>
    </div>
  );
}

function ReportsPage() {
  return (
    <div>
      <PageHeader title="Reports" description="Visual insights into sales, pricing and customer behaviour." />
      <div className="grid grid-cols-1 gap-4 lg:grid-cols-2">
        <ChartCard title="Monthly Sales Trend" subtitle="Revenue over the last 7 months">
          <ResponsiveContainer>
            <AreaChart data={monthlySales}>
              <defs>
                <linearGradient id="g1" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="5%" stopColor="oklch(0.55 0.20 255)" stopOpacity={0.5} />
                  <stop offset="95%" stopColor="oklch(0.55 0.20 255)" stopOpacity={0} />
                </linearGradient>
              </defs>
              <CartesianGrid strokeDasharray="3 3" stroke="oklch(0.91 0.015 250)" />
              <XAxis dataKey="month" tick={{ fontSize: 12 }} />
              <YAxis tick={{ fontSize: 12 }} />
              <Tooltip />
              <Area type="monotone" dataKey="sales" stroke="oklch(0.55 0.20 255)" strokeWidth={2} fill="url(#g1)" />
            </AreaChart>
          </ResponsiveContainer>
        </ChartCard>
        <ChartCard title="Customer Type Distribution" subtitle="Regular vs New customers">
          <ResponsiveContainer>
            <PieChart>
              <Pie data={customerTypeDist} dataKey="value" nameKey="name" innerRadius={60} outerRadius={100} paddingAngle={4}>
                {customerTypeDist.map((_, i) => (
                  <Cell key={i} fill={COLORS[i % COLORS.length]} />
                ))}
              </Pie>
              <Legend />
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </ChartCard>
        <ChartCard title="Average Price by Brand" subtitle="Median bid across all configurations">
          <ResponsiveContainer>
            <BarChart data={avgPriceByBrand}>
              <CartesianGrid strokeDasharray="3 3" stroke="oklch(0.91 0.015 250)" />
              <XAxis dataKey="brand" tick={{ fontSize: 12 }} />
              <YAxis tick={{ fontSize: 12 }} />
              <Tooltip />
              <Bar dataKey="price" fill="oklch(0.55 0.20 255)" radius={[6, 6, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </ChartCard>
        <ChartCard title="Top Configurations Sold" subtitle="Units sold by configuration">
          <ResponsiveContainer>
            <BarChart data={topConfigs} layout="vertical" margin={{ left: 30 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="oklch(0.91 0.015 250)" />
              <XAxis type="number" tick={{ fontSize: 12 }} />
              <YAxis dataKey="config" type="category" tick={{ fontSize: 11 }} width={140} />
              <Tooltip />
              <Bar dataKey="sold" fill="oklch(0.65 0.18 220)" radius={[0, 6, 6, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </ChartCard>
      </div>
    </div>
  );
}