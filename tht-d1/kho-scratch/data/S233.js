makeLesson("S233", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "Khóa",
        0
      ],
      [
        "set",
        "Nhân",
        3
      ],
      [
        "set",
        "Gốc",
        2
      ],
      [
        "set",
        "Số",
        2
      ],
      [
        "set",
        "Lần",
        0
      ],
      [
        "set",
        "Vòng",
        0
      ],
      [
        "set",
        "Tổng",
        0
      ],
      [
        "wipe",
        "Dãy"
      ],
      [
        "go",
        -40,
        30
      ],
      [
        "say",
        "Chọn số nhân"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "if",
        [
          "=",
          [
            "var",
            "Khóa"
          ],
          0
        ],
        [
          [
            "set",
            "Khóa",
            1
          ],
          [
            "send",
            "Nhân"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Nhân"
      ],
      [
        "repeat",
        8,
        [
          [
            "if",
            [
              "=",
              [
                "var",
                "Vòng"
              ],
              0
            ],
            [
              [
                "set",
                "Số",
                [
                  "mod",
                  [
                    "×",
                    [
                      "var",
                      "Số"
                    ],
                    [
                      "var",
                      "Nhân"
                    ]
                  ],
                  10
                ]
              ],
              [
                "add",
                "Lần",
                1
              ],
              [
                "add",
                "Tổng",
                [
                  "var",
                  "Số"
                ]
              ],
              [
                "push",
                [
                  "var",
                  "Số"
                ],
                "Dãy"
              ],
              [
                "dx",
                15
              ],
              [
                "if",
                [
                  "=",
                  [
                    "var",
                    "Số"
                  ],
                  [
                    "var",
                    "Gốc"
                  ]
                ],
                [
                  [
                    "set",
                    "Vòng",
                    [
                      "var",
                      "Lần"
                    ]
                  ]
                ]
              ]
            ]
          ]
        ]
      ],
      [
        "either",
        [
          ">",
          [
            "var",
            "Vòng"
          ],
          0
        ],
        [
          [
            "send",
            "Khoanh"
          ]
        ],
        [
          [
            "say",
            "Chưa quay"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Khoanh"
      ],
      [
        "wear",
        "Hai"
      ],
      [
        "say",
        "Khoanh"
      ]
    ],
    [
      2,
      [
        "receive",
        "Khoanh"
      ],
      [
        "set",
        "Giờ",
        [
          "var",
          "Vòng"
        ]
      ],
      [
        "say",
        [
          "join",
          "Lần ",
          [
            "var",
            "Vòng"
          ]
        ]
      ]
    ],
    [
      3,
      [
        "flag"
      ],
      [
        "wear",
        "Một"
      ],
      [
        "go",
        130,
        -50
      ]
    ],
    [
      3,
      [
        "receive",
        "Khoanh"
      ],
      [
        "wear",
        "Hai"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Nhân",
    "Gốc",
    "Số",
    "Lần",
    "Vòng",
    "Tổng",
    "Giờ"
  ],
  "lists": {
    "Dãy": []
  },
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        0,
        3
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Nhân",
        5
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Số": 2,
    "Lần": 4,
    "Vòng": 4,
    "Tổng": 20,
    "Nhân": 3,
    "Gốc": 2,
    "Giờ": 4,
    "x": 20,
    "y": 30,
    "startX": -40,
    "list": "6,8,4,2",
    "Khóa": 1,
    "say": "Lần 4"
  },
  "hint": "Nhân với 5:Đổi Nhân từ 3 thành 5.",
  "positions": [
    [
      -40,
      30
    ],
    [
      120,
      40
    ],
    [
      -150,
      90
    ],
    [
      130,
      -50
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    36,
    36
  ],
  "layers": [
    4,
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Thẻ số. Bắt đầu từ chữ số 2, nhân 3 rồi chỉ giữ hàng đơn vị. Khoanh đúng lần chữ số cuối quay lại 2.",
    "call": "Khoanh lúc chữ số cuối quay lại",
    "alt": 4
  },
  "printBreak": {
    "2": 2
  }
});
