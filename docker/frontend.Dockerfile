FROM node:22

WORKDIR /app

COPY package.json package-lock.json ./
RUN npm ci && chown -R node:node /app/node_modules

COPY --chown=node:node . .

USER node

CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]
