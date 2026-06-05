# Compliance Knowledge Agent - React UI

Modern web interface for the Compliance Knowledge Agent RAG system. Built with React 18 and Vite.

## Features

- 🔍 **Query Interface** - Ask compliance questions with jurisdiction context
- 📊 **Results Display** - View answers with citations and confidence scores
- ✓ **Approval Workflow** - Human-in-the-loop approval for low-confidence responses
- 📋 **Audit Log** - Track all queries, answers, and approval decisions
- 📈 **Statistics** - View compliance query analytics

## Quick Start

### Installation

```bash
cd frontend
npm install
```

### Development

Start the development server (runs on port 3000):

```bash
npm run dev
```

The app will auto-proxy API requests to `http://localhost:8000`.

### Build

Create a production build:

```bash
npm run build
```

Preview the production build locally:

```bash
npm run preview
```

## Project Structure

```
frontend/
├── src/
│   ├── components/          # React components
│   │   ├── Header.jsx       # App header
│   │   ├── QueryInterface.jsx # Query form
│   │   ├── ResultsDisplay.jsx # Answer display
│   │   ├── ApprovalGate.jsx  # Approval workflow
│   │   └── AuditLog.jsx     # Query history
│   ├── styles/              # CSS files
│   │   ├── index.css        # Global styles
│   │   ├── App.css          # App layout
│   │   ├── Header.css
│   │   ├── QueryInterface.css
│   │   ├── ResultsDisplay.css
│   │   ├── ApprovalGate.css
│   │   └── AuditLog.css
│   ├── main.jsx            # Entry point
│   └── App.jsx             # Root component
├── index.html              # HTML template
├── vite.config.js          # Vite configuration
└── package.json            # Dependencies
```

## Components

### Header
- Application title and branding
- System status indicator
- Visual feedback for API connectivity

### QueryInterface
- Text input for compliance questions
- Jurisdiction selector (US, EU, UK, APAC)
- Example questions for quick access
- Loading state during processing

### ResultsDisplay
- Question echo-back
- Answer with full text
- Confidence score visualization
- Approval status badge
- Citations and source documents list

### ApprovalGate
- Human review interface for pending responses
- Confidence threshold explanation
- Answer review summary
- Approve/Reject buttons
- Approval checklist for compliance officers

### AuditLog
- Table of all queried questions
- Expandable rows for details
- Statistics dashboard
- Filter by approval status
- Query history and analytics

## Configuration

### API Proxy

The dev server proxies all `/api/*` requests to the backend:

```javascript
// vite.config.js
proxy: {
  '/api': {
    target: 'http://localhost:8000',
    changeOrigin: true
  }
}
```

To use a different backend:
1. Update `target` in `vite.config.js`
2. Restart the dev server

## API Integration

The frontend communicates with the FastAPI backend:

- **POST /api/v1/query** - Submit a compliance question
- **POST /api/v1/approval** - Submit approval decision
- **GET /api/v1/audit** - Fetch audit log

## Styling

The UI uses a custom CSS design with:
- Purple gradient theme (#667eea to #764ba2)
- Responsive grid layouts
- Smooth transitions and animations
- Mobile-first responsive design
- Accessibility-friendly colors

## Browser Support

- Chrome/Edge 90+
- Firefox 88+
- Safari 14+

## Dependencies

- **react** 18.2.0 - UI library
- **react-dom** 18.2.0 - DOM rendering
- **axios** 1.6.0 - HTTP client (optional, can use fetch)

## Development Tools

- **vite** 4.4.0 - Fast build tool
- **@vitejs/plugin-react** 4.0.0 - React support

## Troubleshooting

### API Connection Issues

If you get CORS errors:
1. Ensure backend is running on port 8000
2. Check that FastAPI has CORS middleware enabled
3. Verify proxy in vite.config.js

### Port Already in Use

If port 3000 is busy:
```bash
npm run dev -- --port 3001
```

### Build Errors

Clear node_modules and reinstall:
```bash
rm -rf node_modules package-lock.json
npm install
npm run build
```

## Deployment

### Docker

```dockerfile
# Build
FROM node:18-alpine AS build
WORKDIR /app
COPY package.json .
RUN npm install
COPY . .
RUN npm run build

# Serve
FROM node:18-alpine
RUN npm install -g serve
COPY --from=build /app/dist /app
EXPOSE 3000
CMD ["serve", "-s", "/app", "-l", "3000"]
```

### Nginx

```nginx
server {
    listen 80;
    location / {
        root /usr/share/nginx/html;
        try_files $uri /index.html;
    }
    location /api {
        proxy_pass http://backend:8000;
    }
}
```

## Contributing

1. Create a feature branch
2. Make changes
3. Test locally: `npm run dev`
4. Submit PR

## License

Same as main project - Proprietary Banking & Financial Services

---

**UI Version**: 1.0.0  
**Last Updated**: June 4, 2026  
**Status**: Production Ready
