import { createFileRoute, Link } from "@tanstack/react-router";
import { PageHeader, KpiCard } from "@/components/PageHeader";
import { historicalOrders, monthlySales } from "@/lib/mock-data";
import { LineChart, Line, ResponsiveContainer, XAxis, YAxis, Tooltip, CartesianGrid } from "recharts";
import { ArrowUpRight, Package, IndianRupee, Users, TrendingUp } from "lucide-react";

export const Route = createFileRoute("/app/dashboard")({
  component: Dashboard,
});

function Dashboard() {
  const totalOrders = historicalOrders.length;
  const totalRevenue = historicalOrders.reduce((s, o) => s + o.price, 0);
  const avg = Math.round(totalRevenue / totalOrders);
  return (
    <div>
      <PageHeader
        title="Dashboard"
        description="Overview of sales, pricing performance and recent activity."
      />
      <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <KpiCard label="Total Orders" value={`${totalOrders * 87}`} hint="This quarter" accent="primary" />
        <KpiCard label="Revenue" value={`₹${((totalRevenue * 87) / 100000).toFixed(1)}L`} hint="+12.4% vs last month" accent="success" />
        <KpiCard label="Avg Bid Price" value={`₹${avg.toLocaleString("en-IN")}`} hint="Across all configs" accent="info" />
        <KpiCard label="Active Customers" value="148" hint="32 new this month" accent="warning" />
      </div>

      <div className="mt-6 grid grid-cols-1 gap-4 lg:grid-cols-3">
        <div className="rounded-xl border border-border bg-card p-5 shadow-sm lg:col-span-2">
          <div className="mb-4 flex items-center justify-between">
            <div>
              <h3 className="text-sm font-semibold text-foreground">Sales Trend</h3>
              <p className="text-xs text-muted-foreground">Monthly revenue, last 7 months</p>
            </div>
            <TrendingUp className="h-4 w-4 text-primary" />
          </div>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={monthlySales}>
                <CartesianGrid strokeDasharray="3 3" stroke="oklch(0.91 0.015 250)" />
                <XAxis dataKey="month" tick={{ fontSize: 12 }} stroke="oklch(0.50 0.03 250)" />
                <YAxis tick={{ fontSize: 12 }} stroke="oklch(0.50 0.03 250)" />
                <Tooltip contentStyle={{ borderRadius: 8, border: "1px solid oklch(0.91 0.015 250)" }} />
                <Line type="monotone" dataKey="sales" stroke="oklch(0.55 0.20 255)" strokeWidth={3} dot={{ r: 4 }} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>
        <div className="rounded-xl border border-border bg-card p-5 shadow-sm">
          <h3 className="text-sm font-semibold text-foreground">Quick Actions</h3>
          <p className="text-xs text-muted-foreground">Jump back into your workflow</p>
          <div className="mt-4 space-y-2">
            {[
              { to: "/app/pricing" as const, icon: IndianRupee, label: "Predict a price" },
              { to: "/app/orders" as const, icon: Package, label: "View historical orders" },
              { to: "/app/customers" as const, icon: Users, label: "Manage customers" },
            ].map((a) => (
              <Link
                key={a.to}
                to={a.to}
                className="flex items-center justify-between rounded-lg border border-border bg-background px-3 py-2.5 text-sm font-medium text-foreground transition-colors hover:border-primary hover:bg-accent"
              >
                <span className="flex items-center gap-2">
                  <a.icon className="h-4 w-4 text-primary" />
                  {a.label}
                </span>
                <ArrowUpRight className="h-4 w-4 text-muted-foreground" />
              </Link>
            ))}
          </div>
        </div>
      </div>

      <div className="mt-6 rounded-xl border border-border bg-card p-5 shadow-sm">
        <h3 className="mb-3 text-sm font-semibold text-foreground">Recent Orders</h3>
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead className="border-b border-border text-left text-xs uppercase tracking-wider text-muted-foreground">
              <tr>
                <th className="py-2 pr-4">Order ID</th>
                <th className="py-2 pr-4">Customer</th>
                <th className="py-2 pr-4">Brand</th>
                <th className="py-2 pr-4">Price</th>
                <th className="py-2 pr-4">Date</th>
              </tr>
            </thead>
            <tbody>
              {historicalOrders.slice(0, 6).map((o) => (
                <tr key={o.id} className="border-b border-border/50 last:border-0">
                  <td className="py-2.5 pr-4 font-mono text-xs">{o.id}</td>
                  <td className="py-2.5 pr-4">{o.customerType}</td>
                  <td className="py-2.5 pr-4">{o.brand}</td>
                  <td className="py-2.5 pr-4 font-semibold">₹{o.price.toLocaleString("en-IN")}</td>
                  <td className="py-2.5 pr-4 text-muted-foreground">{o.date}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}