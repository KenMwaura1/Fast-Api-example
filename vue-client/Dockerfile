FROM node:24-alpine

WORKDIR /usr/src/app

COPY package.json yarn.lock ./

RUN corepack enable && corepack yarn install --frozen-lockfile

COPY . .

EXPOSE 5173

CMD ["corepack", "yarn", "dev", "--host", "0.0.0.0"]
