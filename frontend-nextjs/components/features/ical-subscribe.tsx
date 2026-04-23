'use client';

import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Copy, ExternalLink } from 'lucide-react';

interface ICalSubscribeProps {
  assignee?: string;
}

export function ICalSubscribe({ assignee }: ICalSubscribeProps) {
  const baseUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api';
  const subscribeUrl = assignee
    ? `${baseUrl}/schedules/ical/${assignee}`
    : `${baseUrl}/schedules/ical`;

  const handleCopy = () => {
    navigator.clipboard.writeText(subscribeUrl);
  };

  return (
    <Card className="bg-card border-border">
      <CardHeader>
        <CardTitle className="text-foreground">iCal 订阅</CardTitle>
      </CardHeader>
      <CardContent className="space-y-4">
        <p className="text-sm text-muted-foreground">
          将此链接复制到日历应用（macOS/iOS、Outlook、Google Calendar 等）即可订阅日程。
        </p>

        <div className="flex items-center gap-2">
          <Input
            value={subscribeUrl}
            readOnly
            className="bg-secondary border-border"
          />
          <Button variant="outline" size="sm" onClick={handleCopy}>
            <Copy className="h-4 w-4" />
          </Button>
        </div>

        <Button variant="outline" className="w-full">
          <a href={subscribeUrl} target="_blank" rel="noopener noreferrer" className="flex items-center">
            <ExternalLink className="h-4 w-4 mr-2" />
            打开订阅链接
          </a>
        </Button>
      </CardContent>
    </Card>
  );
}