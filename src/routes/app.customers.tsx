import { createFileRoute } from "@tanstack/react-router";
import { useState } from "react";
import { PageHeader } from "@/components/PageHeader";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Button } from "@/components/ui/button";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";
import { Plus } from "lucide-react";
import { customers as initial } from "@/lib/mock-data";
import { toast } from "sonner";

export const Route = createFileRoute("/app/customers")({
  component: CustomersPage,
});

function CustomersPage() {
  const [rows, setRows] = useState(initial);
  const [form, setForm] = useState({ name: "", type: "New", orders: "0", discount: "0" });

  const add = () => {
    if (!form.name.trim()) {
      toast.error("Customer name is required");
      return;
    }
    const id = `CUST-${String(rows.length + 1).padStart(3, "0")}`;
    setRows([
      ...rows,
      { id, name: form.name, type: form.type, orders: Number(form.orders) || 0, discount: Number(form.discount) || 0 },
    ]);
    setForm({ name: "", type: "New", orders: "0", discount: "0" });
    toast.success("Customer added");
  };

  return (
    <div>
      <PageHeader title="Customer Management" description="View and manage customer accounts." />
      <div className="grid grid-cols-1 gap-6 lg:grid-cols-3">
        <div className="rounded-xl border border-border bg-card p-5 shadow-sm">
          <h3 className="mb-4 text-sm font-semibold text-foreground">Add Customer</h3>
          <div className="space-y-3">
            <div className="space-y-1.5">
              <Label>Customer Name</Label>
              <Input value={form.name} onChange={(e) => setForm({ ...form, name: e.target.value })} placeholder="Acme Corp" />
            </div>
            <div className="space-y-1.5">
              <Label>Customer Type</Label>
              <Select value={form.type} onValueChange={(v) => setForm({ ...form, type: v })}>
                <SelectTrigger><SelectValue /></SelectTrigger>
                <SelectContent>
                  <SelectItem value="New">New</SelectItem>
                  <SelectItem value="Regular">Regular</SelectItem>
                </SelectContent>
              </Select>
            </div>
            <div className="space-y-1.5">
              <Label>Total Orders</Label>
              <Input type="number" value={form.orders} onChange={(e) => setForm({ ...form, orders: e.target.value })} />
            </div>
            <div className="space-y-1.5">
              <Label>Discount %</Label>
              <Input type="number" value={form.discount} onChange={(e) => setForm({ ...form, discount: e.target.value })} />
            </div>
            <Button onClick={add} className="w-full gap-2">
              <Plus className="h-4 w-4" />
              Add Customer
            </Button>
          </div>
        </div>
        <div className="rounded-xl border border-border bg-card shadow-sm lg:col-span-2">
          <div className="border-b border-border p-4">
            <h3 className="text-sm font-semibold text-foreground">All Customers</h3>
            <p className="text-xs text-muted-foreground">{rows.length} total</p>
          </div>
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead className="bg-muted/50 text-left text-xs uppercase tracking-wider text-muted-foreground">
                <tr>
                  <th className="px-4 py-3">Customer ID</th>
                  <th className="px-4 py-3">Name</th>
                  <th className="px-4 py-3">Type</th>
                  <th className="px-4 py-3 text-right">Orders</th>
                  <th className="px-4 py-3 text-right">Discount</th>
                </tr>
              </thead>
              <tbody>
                {rows.map((c) => (
                  <tr key={c.id} className="border-t border-border hover:bg-accent/30">
                    <td className="px-4 py-3 font-mono text-xs">{c.id}</td>
                    <td className="px-4 py-3 font-medium">{c.name}</td>
                    <td className="px-4 py-3">
                      <span className={`rounded-full px-2 py-0.5 text-xs font-medium ${c.type === "Regular" ? "bg-emerald-100 text-emerald-700" : "bg-sky-100 text-sky-700"}`}>
                        {c.type}
                      </span>
                    </td>
                    <td className="px-4 py-3 text-right">{c.orders}</td>
                    <td className="px-4 py-3 text-right font-semibold text-primary">{c.discount}%</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
}