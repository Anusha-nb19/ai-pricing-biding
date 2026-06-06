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
import { Save } from "lucide-react";
import { toast } from "sonner";

export const Route = createFileRoute("/app/settings")({
  component: SettingsPage,
});

function SettingsPage() {
  const [form, setForm] = useState({
    company: "Acme Computing Pvt Ltd",
    currency: "INR",
    tax: "18",
    discount: "5",
  });

  const save = () => {
    localStorage.setItem("acps_settings", JSON.stringify(form));
    toast.success("Settings saved");
  };

  return (
    <div>
      <PageHeader title="Settings" description="Configure your organisation defaults." />
      <div className="max-w-2xl rounded-xl border border-border bg-card p-6 shadow-sm">
        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
          <div className="space-y-1.5 sm:col-span-2">
            <Label>Company Name</Label>
            <Input value={form.company} onChange={(e) => setForm({ ...form, company: e.target.value })} />
          </div>
          <div className="space-y-1.5">
            <Label>Currency</Label>
            <Select value={form.currency} onValueChange={(v) => setForm({ ...form, currency: v })}>
              <SelectTrigger><SelectValue /></SelectTrigger>
              <SelectContent>
                <SelectItem value="INR">INR — ₹</SelectItem>
                <SelectItem value="USD">USD — $</SelectItem>
                <SelectItem value="EUR">EUR — €</SelectItem>
              </SelectContent>
            </Select>
          </div>
          <div className="space-y-1.5">
            <Label>Tax Percentage</Label>
            <Input type="number" value={form.tax} onChange={(e) => setForm({ ...form, tax: e.target.value })} />
          </div>
          <div className="space-y-1.5">
            <Label>Default Discount %</Label>
            <Input type="number" value={form.discount} onChange={(e) => setForm({ ...form, discount: e.target.value })} />
          </div>
        </div>
        <div className="mt-6">
          <Button onClick={save} className="gap-2">
            <Save className="h-4 w-4" />
            Save Settings
          </Button>
        </div>
      </div>
    </div>
  );
}