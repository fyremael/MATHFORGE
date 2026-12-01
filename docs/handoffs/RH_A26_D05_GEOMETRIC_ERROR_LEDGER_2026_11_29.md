# RH-A26 D05: geometric slope aggregation and pointwise error ledger

Scope: controller MATHFORGE #577; successor to #650 (protected f43fbd2d3058e2706cdb6d0d3eca7191b0b2cfb4). Original archive SHA256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc. Conventional conditional reconstruction of the actual ChTop path, not a claim of genuine geometric input existence, independent kernel attestation or certification. No additional Lean compilation.

## Pointwise slope aggregation (LevelOfCongruence)

Fix a translated unit u0 and write <F> for the mean with positive weights d(u0,u) over the nonempty finite family W(u0). In MeanBoundSecondForm, s=<muN-h>, uF=max(muMaxN-h)-s >=0 since muN<=muMaxN. Set A=nT*a, S=sumA, M=m, ellW=log|W|, F=Fo, G=Ga, P=muCC. Use the actual QuotientSlopeBoundsWith, not the older Lo containing Tterm. Let Lbar=<Lo5>, R=cSlope*A*La, r=M/k, V=Vvar. All references to slopes here are abstract inequalities supplied by D.Slopes and QuotientSlopeBoundsWith. The pointwise assertion is not obtained by substituting an unweighted global average.

For each u the lower quotient slope estimate is muN-h >= muM+G+F-Ee-h-Lo5. The lower muM bound is -R(1+r). DIV says P+h-F <= SDiv-S log(T)+EDiv. Since S>=0 and Count5 supplies log(T)>=Lam5, combining with Ee<=M(S*lg+cE*B0) gives
muN-h >= G+P-K5v5-Lo5,
where K5v5=R(1+r)+M(S*lg+cE*B0)+SDiv-S*Lam5+EDiv. Taking the positive weighted mean proves s_lower5.

For every u,v in the SAME W(u0), subtract lower quotient slope at v from upper quotient slope at u, with h removed. The G+F terms cancel. The M-slope difference is <=R(2+r). EComp5 bounds the difference of -Ee by 2M*cE*B0. HComp bounds h(v)-h(u) after correcting each h by S log(T); Count5 controls the residual difference by S*cCount*log(k). Their total V=2M*cE*B0+cH*(A*La+M*B0)+S*cCount*log(k). Thus (muMaxN(u)-h(u))-(muN(v)-h(v)) <= K3+Lo5(v), K3=R(2+r)+V+cSl1*M*B0. Average over v and maximize over u to get uF<=K3+Lbar. This proves u_function_le_mean, not a bound on every individual geometric slope in isolation.

Expand log(w*v/pi)=log w+log v-log pi using positive w,v, f>0. SDiv contains the opposite volume-normalization term; the M*S*lg terms cancel. The source key_identity5 yields SDiv-S*Lam5+M*S*lg=Main+S*cCount*(La+M^2*La/k), hence K5v5=Main+K0v5, with K0v5=the counting term + EDiv + M*cE*B0 + R(1+r). This removes the auxiliary log volume v exactly, not by bounding it.

SlopeIneq supplies s-P <= ellW + (1-del)^(-1)*[4uF log(1+HH/uF)+(eta+4sqrt(e))*HH]. This is a substantive input; Ga_bound5 does not prove SlopeIneq. Set X=x^cHH, HH<=X*b, U=K3+Lbar. For u=uF>0 the tangent inequality log z<=z-1 gives
u log(1+HH/u) <= u log(1+X)+(HH-X*u)/(1+X)
<= U log(1+X)+b*X/(1+X)
<= (U+b)log(1+X).
For u=0 the term is zero (also the continuous extension); U>=0. The last step uses log(1+X)>=X/(1+X). Since 0<=del<=delBar<1, 0<=eta<=etaBar, 0<=e<=eBar<=1/4, both terms in the bracket are nonnegative, so replacing parameters by bars gives a valid upper bound. Combine s_lower5 and key_identity5 to recover Ga_bound5:
G <= Main+ellW+K0v5+Lbar+(1-delBar)^(-1)*[4log(1+X)*(K3+Lbar+b)+(etaBar+4sqrt(eBar))*X*b].

Lo5=cSl1*IO+cSl1*nT*M*(a/k+b')*log(T)+cSl1*Xpp+1. Its log(T) coefficient is nonnegative; Count5 gives log(T)<=cCount*M*L, so Lbar<=cSl1*IO+K7v5. This is the theorem weighted_mean_lower_bound_le (an upper bound on the lower-slope loss, not a lower bound on the mean). LossBounds gives IO<=LoP and ASK-G<=LoP separately for each u0. Hence Lbar<=MLo5 and, by nonnegative log coefficient, ASK-Main<=ErrX5at. This is the pointwise each_unit_bound_statement consumed by ChTop, no illicit use of an average in a pointwise argument.

## Exact seven-coefficient budget (core_ineq)

Let y=x^eps, yD=x^(eDiv*eps), yL=x^(eLoss*eps), all >=1. A=nT*a, r=M^2/k, q=M/k, E=A(1+r)+M(B0+Nc)=ErrText, P0=yD*yL*y*E. Conditions: nT,a>=1, 0<=b<=a, M>=0,k>0,q<=1,M*b<=a, L,La in [0,2y], 0<=b'<=a/k, 0<=Xpp<=a, 0<=S<=2A, B0,Nc>=0, ellW<=a, 0<=lk<=g*y, 0<=lH<=h*y, 0<=dI<=2, et<=K*y*A, seven coefficients cDiv,cE,cH,cCount,cSlope,cSl1,cLoss in [0,K], h,g>=1, y>=200(1+K)^2*h*g. Note E>=1 and each A, Ar, MB0, M(B0+Nc), a <=E; yD,yL,y<=yD*yL*y.

Break ErrX5at into additive groups:
T1=S*cCount*La*(1+r)<=4K P0;
T2a=cDiv*A*La<=2K P0;
T2b=cDiv*M*(B0+Nc)*yD<=K P0;
T3=M*cE*B0<=K P0;
T4=cSlope*A*La*(1+q)<=4K P0;
T5=ellW<=P0;
T6=cLoss*nT*M*b*yL<=K P0;
T7=cSl1*T6+cSl1*nT*M^2*(a/k+b')*cCount*L+cSl1*Xpp+1 <=(5K^2+K+1)P0.
Indeed the middle term of T7 is <=4K^2 P0 from nT*M^2*(a/k+b')<=2Ar<=2E. These bounds sum to (5K^2+14K+2)P0. The entire UBar5+b is <=(5K^2+13K+2Kg+2)P0: slope term <=6K P0, 2T3<=2K P0, height comparison <=3K P0, S*cCount*lk<=2Kg P0, cSl1*MB0<=K P0, T7 as above, b<=P0. Trace et<=K P0. Consequently the full expression is bounded by
(5K^2+14K+2)P0+2[4hy(5K^2+13K+2Kg+2)P0+KP0].
Since y>=1, this is <= yP0*(5K^2+16K+2+8h(5K^2+13K+2Kg+2)). The coefficient is <=(45K^2+136K+18)*h*g <=200(1+K)^2*h*g <=y (difference 155K^2+264K+182>=0). Therefore ErrX5at<=y^2 P0 = x^((eDiv+eLoss+3)*eps)*ErrText. All comparisons remain valid for a possibly signed ellW or et under the stated upper bounds: the bracket used to upper-bound dI's product is nonnegative. This proves the actual scalar core without relying on numerical checks.

## Actual size windows and a necessary trace condition

In PChain.errX5at_le, ErrWindows supplies not just bounded etaBar and eBar but the scaled trace inequality
(etaBar+4sqrt(eBar))*x^cHH*b <= K*x^eps*nT*a.
The factor dI=(1-delBar)^(-1) lies in [0,2] since delBar<=1/2. LargeX supplies log x<=y and KBig<=y with h=1+cHH, g=1+eK. Then log(1+x^cHH)<=h*y and log k<=g*y from k<=x^eK. Since eps<=1, M<=x^(1/2+eps/2)<=x; xm<=k and xb<=a imply M<=k and Mb<=a. The condition on |W| gives ellW<= (k-3)log 2<=k<=a. Every scalar hypothesis in core_ineq is thus instantiated by ErrWindows and LargeX; its conclusion is exactly errX5at_le. The stronger neighboring exponent CErr7=max(eDiv+1,eLoss+2,3) is not used in the traced ChTop/core_gm path; no substitution is made.

The source explicitly refutes the tempting weaker theorem error_sizes_weak_false. Its model has x=a=k=100000, eps=eDiv=eLoss=1, cHH=10, K=eK=1, m=nT=b=b'=B0=Nc=1, etaBar=1, eBar=delBar=0; all other seven coefficients are one, Xpp=3. E=100003; KBig=17600<=x and log x<=x. Even with nonnegative bounded etaBar,eBar the trace term equals x^10=10^50, whereas the claimed ceiling is x^5*100003=1.00003*10^30. All other terms in the error expression are nonnegative in this model. Thus no such bound follows from bounded relative defects alone. This is an existing source counterexample, independently checked, not a defect in the stronger actual theorem. The genuine family must produce the scaled trace condition and uniform constants, not merely posit small defects. 10,800 exact rational sampled scalar cases checked the term bounds and full ledger; the weak-model arithmetic also checked. These are diagnostic controls of the universal derivation above, not a proof of the existence of the families.

## Boundary and next obligation

The actual path is ChTop.ch_top -> each_unit_bound_statement + errX5at_le -> errorBracketSizeWindows, using IdentU and BNBoundsU; the latter replaces B0 and Nc by the finite arithmetic bounds recorded in #650. The pointwise assembly and scalar budget are now reconstructed. The remaining genuine geometric inequalities are not discharged: in particular SlopeIneq from the lattice comparison, QuotientSlopeBoundsWith from the primitive place-length bounds, DIV, Count5, and the scaled trace condition in the actual family. Start with ChainLatticeSizesModelEventually.slope_inequality_of_family and SlopeInequalityOfLattices.function_slope_transfer; then unit_weight_of_primitive and the real primitive data construction. Track the actual source rather than model-only witnesses. No claim of independent certification.

Evidence: exact source manifest SHA256 c9303cb277cfa8a812b950f3c18ca78bd096298eae2f9a2c2e42156cb8b190cf (11 original members, receipt b3c17da76a2f4991b8ee8353939186d2); controls SHA256 f02cdffac45d18dac20b2ff7d601d10f72e8f5f551813085457e3249e37c20a8 (receipt 048af1cc97db4568a736142a55e7ab34). Source reads: 55208240770c4f9689d0c0a8115dbb2c, a5a1b1695990407a86b25e731c43d3ce, 9a9343298fe949aa8caa41cec00db67b, 2ef342958760455290c032a81b9e6b21, 7bc43be59a2d4beba43435e01661d6fa, 6e9ca94b38404d73b8ca158c35848740, 906e65ddf2b14a51a234e997492463ae. Local OS execution only.
