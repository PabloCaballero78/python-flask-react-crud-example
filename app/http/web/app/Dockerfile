# ---- Etapa de compilación ----
FROM node:16-alpine AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
ARG REACT_APP_API_URL=http://localhost:4433
ENV REACT_APP_API_URL=$REACT_APP_API_URL
RUN npm run build

# ---- Etapa de ejecución ----
FROM nginx:1.25-alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/build /usr/share/nginx/html
EXPOSE 80
