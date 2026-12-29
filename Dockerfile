FROM node:26-alpine AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
# Local preview shows drafts. Set to 0 for a build that only contains published entries.
ARG SHOW_DRAFTS=1
ENV PUBLIC_SHOW_DRAFTS=$SHOW_DRAFTS
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
