# Angular — Boas Práticas de Arquitetura

> Referência: Angular 17+. Use este documento como base ao trabalhar com AI assistants em projetos Angular.

---

## 1. Estrutura de Pastas por Feature

Organize o código em módulos por feature (feature-based structure), evitando agrupar por tipo de arquivo.

```
src/
  app/
    core/               # Serviços singleton, guards, interceptors
      auth/
      http/
      guards/
    shared/             # Componentes, pipes e diretivas reutilizáveis
      components/
      pipes/
      directives/
    features/           # Módulos de feature isolados
      home/
      users/
        components/
        services/
        models/
        users.module.ts
        users-routing.module.ts
    app.module.ts
    app-routing.module.ts
```

- Cada feature é autocontida com seus próprios componentes, serviços e rotas
- Serviços utilizados em mais de uma feature vão para `core/`
- Componentes e pipes reutilizáveis vão para `shared/`

---

## 2. Standalone Components (padrão Angular 14+)

Adote **Standalone Components** como padrão para novos componentes, eliminando NgModules desnecessários.

```typescript
// ✅ Correto — Standalone Component
@Component({
  selector: 'app-user-card',
  standalone: true,
  imports: [CommonModule, RouterModule],
  templateUrl: './user-card.component.html',
})
export class UserCardComponent { }
```

```typescript
// ❌ Evitar — NgModule sem necessidade
@NgModule({ declarations: [UserCardComponent] })
export class UsersModule { }
```

- Use NgModule apenas para features com roteamento próprio e múltiplos componentes relacionados
- Arquivo de rotas standalone: `users.routes.ts` exportando `const USERS_ROUTES: Routes`

---

## 3. Componentes Smart (Container) e Dumb (Presentational)

Separe componentes em dois tipos:

| Tipo | Responsabilidade |
|---|---|
| **Smart (Container)** | Gerencia estado, injeta serviços, orquestra dados |
| **Dumb (Presentational)** | Recebe dados via `@Input()`, emite eventos via `@Output()`, sem lógica de negócio |

```typescript
// ✅ Dumb Component
@Component({ selector: 'app-user-card', standalone: true, ... })
export class UserCardComponent {
  @Input() user!: User;
  @Output() selected = new EventEmitter<User>();
}

// ✅ Smart Component
@Component({ selector: 'app-users-page', standalone: true, ... })
export class UsersPageComponent {
  users$ = this.userService.getAll();
  constructor(private userService: UserService) {}
}
```

- Componentes reutilizáveis devem ser **Dumb** e ficar em `shared/components/`
- Componentes de página geralmente são **Smart**

---

## 4. Serviços e Injeção de Dependência

Serviços devem ser stateless sempre que possível. Use `providedIn: 'root'` para singletons globais e a função `inject()` (Angular 14+).

```typescript
@Injectable({ providedIn: 'root' })
export class UserService {
  private http = inject(HttpClient);

  getAll(): Observable<User[]> {
    return this.http.get<User[]>('/api/users');
  }
}
```

- Serviços com estado de feature: providos no nível da rota para evitar vazamento de estado
- Serviços de uso global: `core/` com `providedIn: 'root'`

---

## 5. Roteamento com Lazy Loading

Use lazy loading para todas as features. Código é carregado somente quando necessário.

```typescript
// app-routing.module.ts
const routes: Routes = [
  {
    path: 'users',
    loadComponent: () =>
      import('./features/users/users-page.component').then(m => m.UsersPageComponent),
  },
  {
    path: 'admin',
    loadChildren: () =>
      import('./features/admin/admin.routes').then(m => m.ADMIN_ROUTES),
  },
];
```

**Rotas protegidas com functional guards:**

```typescript
export const authGuard: CanActivateFn = () => inject(AuthService).isLoggedIn();

// Na rota:
{ path: 'admin', canActivate: [authGuard], loadChildren: ... }
```

---

## 6. Comunicação com API via HttpClient

Toda comunicação com APIs externas passa por serviços dedicados com tipagem explícita.

```typescript
@Injectable({ providedIn: 'root' })
export class UserService {
  private http = inject(HttpClient);
  private baseUrl = '/api/users';

  getById(id: number): Observable<User> {
    return this.http.get<User>(`${this.baseUrl}/${id}`);
  }

  create(payload: CreateUserDto): Observable<User> {
    return this.http.post<User>(this.baseUrl, payload);
  }
}
```

**Interceptors para concerns transversais (Angular 15+ functional):**

```typescript
// Auth token
export const authInterceptor: HttpInterceptorFn = (req, next) => {
  const token = inject(AuthService).getToken();
  return next(req.clone({ setHeaders: { Authorization: `Bearer ${token}` } }));
};

// Error handling
export const errorInterceptor: HttpInterceptorFn = (req, next) =>
  next(req).pipe(
    catchError(err => {
      console.error('HTTP Error:', err);
      return throwError(() => err);
    })
  );
```

Registre interceptors em `app.config.ts`:

```typescript
export const appConfig: ApplicationConfig = {
  providers: [
    provideHttpClient(withInterceptors([authInterceptor, errorInterceptor])),
  ],
};
```

---

## 7. State Management com Signals

Use **Signals** (Angular 17+) para estado local e de feature. NgRx somente quando justificado para estado global complexo.

```typescript
// Estado local em componente
@Component({ ... })
export class CounterComponent {
  count = signal(0);
  doubled = computed(() => this.count() * 2);

  increment() { this.count.update(v => v + 1); }
}
```

```typescript
// Estado compartilhado em serviço
@Injectable({ providedIn: 'root' })
export class CartService {
  private items = signal<CartItem[]>([]);
  readonly total = computed(() => this.items().reduce((s, i) => s + i.price, 0));
  readonly count = computed(() => this.items().length);

  add(item: CartItem) { this.items.update(list => [...list, item]); }
  remove(id: number) { this.items.update(list => list.filter(i => i.id !== id)); }
}
```

| Cenário | Abordagem |
|---|---|
| Estado local de UI (toggle, contador) | `signal()` no componente |
| Estado compartilhado entre componentes da feature | Serviço com `signal()` provido na feature |
| Estado global complexo com fluxos assíncronos | NgRx (justificado explicitamente) |

---

## 8. Tipagem e Modelos de Dados

Use interfaces TypeScript para modelar dados. Nunca use `any`.

```typescript
// models/user.model.ts
export interface User {
  id: number;
  name: string;
  email: string;
  role: 'admin' | 'user';
  createdAt: Date;
}

export interface CreateUserDto {
  name: string;
  email: string;
}

export interface UpdateUserDto extends Partial<CreateUserDto> {}
```

- Use `unknown` em vez de `any` quando o tipo é incerto e refine com type guards
- DTOs para requisições (entrada) e interfaces para respostas (saída)

---

## 9. Convenções de Nomenclatura

| Tipo | Arquivo | Classe / Export |
|---|---|---|
| Componente | `user-card.component.ts` | `UserCardComponent` |
| Serviço | `user.service.ts` | `UserService` |
| Guard (functional) | `auth.guard.ts` | `authGuard` |
| Interceptor (functional) | `auth.interceptor.ts` | `authInterceptor` |
| Interface/Model | `user.model.ts` | `User` |
| Enum | `role.enum.ts` | `Role` |
| Pipe | `format-date.pipe.ts` | `FormatDatePipe` |
| Rotas standalone | `users.routes.ts` | `USERS_ROUTES` |
| Diretiva | `highlight.directive.ts` | `HighlightDirective` |

- Pastas sempre em `kebab-case`
- Classes em `PascalCase`
- Constantes exportadas em `SCREAMING_SNAKE_CASE`
- Variáveis e funções em `camelCase`
